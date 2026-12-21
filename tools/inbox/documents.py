"""Read public documents without a signed-in browser. Preserve slide and figure context."""
import io
import re
from threading import Lock
from urllib.parse import urlsplit

from . import article
from .video import MissingEvidence

PDF_LOCK = Lock()  # PDFium calls must be serialized.


def read(url):
    parts = urlsplit(url)
    doc = (parts.hostname == "docs.google.com"
           and re.match(r"/(presentation|document)/d/([\w-]+)(?:/|$)", parts.path))
    if doc:
        suffix = "export/pdf" if doc[1] == "presentation" else "export?format=pdf"
        url = f"https://docs.google.com/{doc[1]}/d/{doc[2]}/{suffix}"
    elif parts.path.lower().endswith((".txt", ".md")) and parts.hostname != "github.com":
        data = article.fetch(url, 300_000, redirects=3)
        if data and not data.lstrip().startswith(b"<") and b"\x00" not in data:
            return data.decode("utf-8-sig"), []
        return None
    elif not (parts.path.lower().endswith(".pdf") or
              (parts.hostname == "arxiv.org" and parts.path.startswith("/pdf/"))):
        return None
    data = article.fetch(url, 32_000_000, redirects=3)
    if not data.startswith(b"%PDF-"):
        return None
    with PDF_LOCK:
        return pages(data)


def pages(data):
    try:
        import pypdfium2 as pdf
        from PIL import Image  # Required by the bitmap converter.
    except ImportError as exc:
        raise MissingEvidence("Install the local PDF reader dependencies.") from exc
    text, images, size = [], [], 0
    try:
        with pdf.PdfDocument(data) as document:
            count = len(document)
            if not 0 < count <= 240:
                raise MissingEvidence("PDF exceeds the page limit.")
            sample = {round(i * (count - 1) / 11) for i in range(12)}
            for i in range(count):
                page = document[i]
                try:
                    content = page.get_textpage().get_text_bounded().strip()
                    size += len(content.encode("utf8"))
                    if size > 280_000:
                        raise MissingEvidence("PDF exceeds the text limit.")
                    label = f"Page {i + 1}"
                    if i in sample:
                        bitmap = page.render(scale=1200 / max(page.get_size()))
                        buffer = io.BytesIO()
                        bitmap.to_pil().convert("RGB").save(buffer, "JPEG", quality=85)
                        images.append(buffer.getvalue())
                        label += f" (photo {len(images)})"
                    text.append(label + "\n" + content)
                finally:
                    page.close()
    except (ValueError, OSError, pdf.PdfiumError) as exc:
        raise MissingEvidence("Could not read the public PDF.") from exc
    if count > len(images) and size < 30 * count:
        raise MissingEvidence("Insufficient extractable text on unsampled pages.")
    return "PDF text with sampled page images.\n" + "\n".join(text), images
