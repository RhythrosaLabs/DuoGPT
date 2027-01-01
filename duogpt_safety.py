"""Shared credential and image-output boundaries for the desktop clients."""
import html
import json
import os
from io import BytesIO
from urllib.parse import urljoin, urlsplit

import httpx
from PIL import Image

MAX_IMAGE_BYTES = 16 * 1024 * 1024
MAX_PIXELS = 16_000_000


def load_api_key(path="api_key.json"):
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if key:
        return key
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)
        key = data.get("api_key") if isinstance(data, dict) else None
        return key.strip() if isinstance(key, str) and key.strip() else None
    except (OSError, ValueError):
        return None


def plain_qt_text(value):
    return html.escape(str(value)).replace("\n", "<br>")


def safe_spreadsheet_cell(value):
    if isinstance(value, str) and (value.lstrip().startswith(("=", "+", "-", "@")) or value.startswith(("\t", "\r", "\n"))):
        return "'" + value
    return value


def validate_image_url(url):
    parts = urlsplit(url)
    host = (parts.hostname or "").lower().rstrip(".")
    if (parts.scheme != "https" or parts.username is not None or parts.password is not None
            or parts.port not in (None, 443)
            or not host.endswith((".blob.core.windows.net", ".oaiusercontent.com"))):
        raise ValueError("Image must be an HTTPS OpenAI media URL.")


def download_generated_image(url):
    """Fetch provider media, never with the OpenAI API Authorization header."""
    with httpx.Client(auth=None, follow_redirects=False,
                      headers={"Accept-Encoding": "identity"}, timeout=30.0) as client:
        for hop in range(4):
            validate_image_url(url)
            with client.stream("GET", url) as response:
                if 300 <= response.status_code < 400:
                    if hop == 3 or not response.headers.get("Location"):
                        raise ValueError("Image redirect limit exceeded.")
                    url = urljoin(url, response.headers["Location"])
                    continue
                response.raise_for_status()
                if response.headers.get("Content-Encoding", "identity").lower() != "identity":
                    raise ValueError("Unsupported image transfer encoding.")
                data = bytearray()
                for chunk in response.iter_bytes(chunk_size=65536):
                    if len(data) + len(chunk) > MAX_IMAGE_BYTES:
                        raise ValueError("Image exceeds the download limit.")
                    data.extend(chunk)
                with Image.open(BytesIO(data)) as image:
                    if image.width * image.height > MAX_PIXELS:
                        raise ValueError("Image exceeds the pixel limit.")
                    if image.format not in {"PNG", "JPEG", "WEBP"}:
                        raise ValueError("Unsupported image file.")
                    image.verify()
                return bytes(data)
    raise ValueError("Image redirect limit exceeded.")
