from urllib.parse import urlparse
import re


def extract_domain(url: str):
    """Return the domain name from a URL, or None for invalid input."""
    if not url:
        return None

    parsed = urlparse(url)
    hostname = parsed.hostname
    if not hostname:
        return None

    return hostname[4:] if hostname.startswith("www.") else hostname


def slugify(text: str) -> str:
    """Convert text into a lowercase kebab-case slug."""
    if not text:
        return ""

    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return re.sub(r"-+", "-", text).strip("-")
