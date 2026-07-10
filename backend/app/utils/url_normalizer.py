import re
from urllib.parse import urlparse

# Regular expression to validate standard URL syntax
URL_REGEX = re.compile(
    r'^(?:http|ftp)s?://'  # http:// or https://
    r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  # domain...
    r'localhost|'  # localhost...
    r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
    r'(?::\d+)?'  # optional port
    r'(?:/?|[/?]\S+)$', re.IGNORECASE
)

def validate_url(url: str) -> bool:
    """
    Checks if a URL has a valid structure.
    If it lacks a scheme, prepends 'http://' to validate if it's otherwise correctly structured.
    """
    if not url:
        return False
        
    url = url.strip()
    if not re.match(r'^https?://', url, re.IGNORECASE):
        url = "http://" + url
        
    return bool(URL_REGEX.match(url))

def normalize_url(url: str) -> str:
    """
    Normalizes a URL:
    - Trims whitespace.
    - Prepends http:// if no protocol is present.
    - Standardizes hostnames to lowercase.
    """
    if not url:
        return ""
        
    url = url.strip()
    
    # If no protocol, add http:// by default
    if not re.match(r'^https?://', url, re.IGNORECASE):
        url = "http://" + url
        
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path
    params = parsed.params
    query = parsed.query
    fragment = parsed.fragment
    
    # Reassemble normalized URL
    normalized = f"{scheme}://{netloc}"
    if path:
        normalized += path
    if params:
        normalized += f";{params}"
    if query:
        normalized += f"?{query}"
    if fragment:
        normalized += f"#{fragment}"
        
    return normalized

def extract_domain(url: str) -> str:
    """
    Extracts the netloc/domain name from a normalized URL.
    """
    normalized = normalize_url(url)
    parsed = urlparse(normalized)
    # Remove port if present
    netloc = parsed.netloc.split(':')[0]
    return netloc
