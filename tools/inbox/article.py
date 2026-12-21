"""Read attached X articles or static public pages without following embedded links."""
from html.parser import HTMLParser
from http.client import HTTPSConnection, HTTPException
from ipaddress import ip_address
import os
import socket
import ssl
from urllib.parse import urljoin, urlsplit

from .video import MissingEvidence, article_video


def attached(article):
    """Use the article body, never a headline or preview in place of the body."""
    content = article.get("content") or {}
    blocks = content.get("blocks")
    if not isinstance(blocks, list) or not blocks:
        raise MissingEvidence("Missing X article body")
    figures, clips = [], []
    media = article.get("media_entities", [])
    if not isinstance(media, list):
        raise MissingEvidence("Unreadable article attachments")
    if article.get("cover_media") is not None:
        media = [article["cover_media"], *media]
    for entity in media:
        info = entity.get("media_info", entity)
        if "video_info" in info:
            clips.append(article_video(info["video_info"]["variants"]))
        elif info.get("original_img_url"):
            figures.append(info["original_img_url"])
        else:
            raise MissingEvidence("Unsupported article attachment")

    media_ids = {str(entry["media_id"]) for entry in media if "media_id" in entry}
    body = block_text(blocks, content.get("entityMap", []), media_ids)
    return "\n".join(filter(None, (article.get("title"), body))), figures, clips


def block_text(blocks, entities, media_ids):
    """Keep code samples in reading order and stop on unresolved embeds."""
    if isinstance(entities, list):
        entities = {str(entry["key"]): entry["value"] for entry in entities}
    for entity in entities.values():
        if entity["type"] == "MEDIA":
            items = entity["data"]["mediaItems"]
            if not items or any(str(item["mediaId"]) not in media_ids for item in items):
                raise MissingEvidence("Missing article attachment")
        elif entity["type"] == "TWEET":
            raise MissingEvidence("Unreviewed post embedded in article")
    paragraphs = []
    for block in blocks:
        paragraphs.append(block["text"])
        ranges = block.get("entityRanges", [])
        if block.get("type") == "atomic" and not ranges:
            raise MissingEvidence("Missing article embed")
        for span in ranges:
            entity = entities[str(span["key"])]
            if entity["type"] == "MARKDOWN":
                paragraphs.append(entity["data"]["markdown"])
            elif block.get("type") == "atomic" and entity["type"] != "MEDIA":
                raise MissingEvidence("Unsupported article embed")
    if sum(map(len, paragraphs)) > 110_000:
        raise MissingEvidence("Oversized X article")
    body = "\n".join(paragraphs).strip()
    if not body:
        raise MissingEvidence("Empty X article")
    return body


def fetch(url, limit, *, location=False, redirects=0):
    if os.getenv("CI") or os.getenv("HANDBOOK_OFFLINE"):
        raise MissingEvidence("Live intake disabled during verification")
    parts = urlsplit(url)
    if (parts.scheme != "https" or not parts.hostname or parts.username is not None
            or parts.port not in (None, 443) or "\\" in url):
        raise MissingEvidence("Expected a public HTTPS page")
    # Connect to the exact public address checked here. Keep the DNS name for TLS and Host.
    addresses = socket.getaddrinfo(parts.hostname, 443, type=socket.SOCK_STREAM)
    if not addresses or any(not ip_address(row[4][0]).is_global for row in addresses):
        raise MissingEvidence("Non-public destination")
    address = next((row for row in addresses if row[0] == socket.AF_INET), addresses[0])
    with socket.socket(*address[:3]) as sock:
        sock.settimeout(20)
        sock.connect(address[4])
        context = ssl.create_default_context()
        conn = HTTPSConnection(parts.hostname, timeout=20)
        try:
            conn.sock = context.wrap_socket(sock, server_hostname=parts.hostname)
            conn.request("GET", (parts.path or "/") + ("?" + parts.query if parts.query else ""),
                         headers={"User-Agent": "Agentic-Enterprise/1.0"})
            with conn.getresponse() as response:
                if redirects and response.status in (301, 302, 303, 307, 308) and response.getheader("Location"):
                    return fetch(urljoin(url, response.getheader("Location")), limit, redirects=redirects-1)
                if location:
                    if response.status in (301, 302, 303, 307, 308) and response.getheader("Location"):
                        return urljoin(url, response.getheader("Location"))
                    return None
                if response.status != 200:
                    return b""
                data = response.read(limit + 1)
                return data if len(data) <= limit else b""
        finally:
            conn.close()


class Body(HTMLParser):
    """Only trust the marked main content of a complete static page."""
    def __init__(self):
        super().__init__()
        self.text = []
        self.images = []
        self.active = self.figure = self.complete = False
        self.hidden = 0

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.active = True
        if self.active:
            if tag in ("script", "style", "nav", "noscript"):
                self.hidden += 1
            if tag == "figure":
                self.figure = True
            if self.figure and not self.hidden and tag == "img":
                self.images.append(dict(attrs).get("src") or "")

    def handle_endtag(self, tag):
        if self.active and tag in ("script", "style", "nav", "noscript"):
            self.hidden = max(0, self.hidden - 1)
        if tag == "figure":
            self.figure = False
        if tag == "main":
            self.active, self.complete = False, self.active

    def handle_data(self, data):
        if self.active and not self.hidden and data.strip():
            self.text.append(data.strip())


def read(url):
    """Return None when the web reader needs to handle a dynamic or non-HTML source."""
    try:
        body = Body()
        body.feed(fetch(url, 2_000_000).decode("utf8"))
        text = "\n".join(body.text)
        if not body.complete or not 350 <= len(text) <= 110_000 or len(body.images) > 4:
            return None
        images = []
        for src in body.images:
            link = urljoin(url, src)
            if not src or urlsplit(link).netloc != urlsplit(url).netloc:
                return None
            data = fetch(link, 4_000_000)
            if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
                return None
            images.append(data)
        return text, images
    except (OSError, HTTPException, ValueError):
        return None
