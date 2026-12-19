"""Read a static public article and its same-site figures. No scripts, cookies or redirects."""
from html.parser import HTMLParser
from http.client import HTTPSConnection, HTTPException
from ipaddress import ip_address
import os
import socket
import ssl
from urllib.parse import urljoin, urlsplit

from .video import MissingEvidence


def fetch(url, limit):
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
