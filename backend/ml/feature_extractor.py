import math
import re
from urllib.parse import urlparse

# Try importing tldextract, fallback to manual parsing if not installed yet
try:
    import tldextract
    HAS_TLDEXTRACT = True
except ImportError:
    HAS_TLDEXTRACT = False

# Popular brands to check for spoofing (typosquatting)
POPULAR_BRANDS = ["google", "paypal", "microsoft", "amazon", "apple", "facebook", "netflix", "ebay", "chase", "bankofamerica", "linkedin"]

# Common URL shorteners
SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly", "adf.ly", 
    "bit.do", "lnkd.in", "db.tt", "qr.ae", "rebrand.ly", "tiny.cc", "shorturl.at"
}

# Suspicious TLDs commonly used in phishing campaigns
SUSPICIOUS_TLDS = {
    "zip", "mov", "cc", "gq", "tk", "ml", "cf", "fit", "surf", "top", "work", "xyz", 
    "bid", "country", "kim", "science", "cricket", "link", "party", "loan", "win", "club"
}

# Suspicious keywords that often appear in phishing subdomains or paths
SUSPICIOUS_KEYWORDS = [
    "login", "signin", "verify", "update", "banking", "secure", "paypal", "ebay", 
    "amazon", "netflix", "account", "support", "billing", "service", "credential", 
    "password", "recover", "webscr", "secure-login", "wallet", "oauth", "auth"
]

def levenshtein_distance(s1: str, s2: str) -> int:
    """Calculates Levenshtein distance between two strings."""
    if len(s1) < len(s2):
        return levenshtein_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)

    previous_row = range(len(s2) + 1)
    for i, c1 in enumerate(s1):
        current_row = [i + 1]
        for j, c2 in enumerate(s2):
            insertions = previous_row[j + 1] + 1
            deletions = current_row[j] + 1
            substitutions = previous_row[j] + (c1 != c2)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row

    return previous_row[-1]

def calculate_entropy(text: str) -> float:
    """Calculates the Shannon Entropy of a string to measure its randomness."""
    if not text:
        return 0.0
    entropy = 0.0
    length = len(text)
    frequencies = {}
    for char in text:
        frequencies[char] = frequencies.get(char, 0) + 1
    for count in frequencies.values():
        p = count / length
        entropy -= p * math.log2(p)
    return entropy

def parse_url_parts(url: str):
    """
    Parses URL parts using tldextract (if available) or standard regex.
    Returns: (subdomain, domain_name, tld)
    """
    if HAS_TLDEXTRACT:
        extracted = tldextract.extract(url)
        return extracted.subdomain, extracted.domain, extracted.suffix
    else:
        # Fallback manual extraction
        parsed = urlparse(url)
        netloc = parsed.netloc.split(':')[0]
        # Remove www
        if netloc.startswith("www."):
            netloc = netloc[4:]
        parts = netloc.split('.')
        if len(parts) >= 3:
            subdomain = ".".join(parts[:-2])
            domain = parts[-2]
            tld = parts[-1]
        elif len(parts) == 2:
            subdomain = ""
            domain = parts[0]
            tld = parts[1]
        else:
            subdomain = ""
            domain = netloc
            tld = ""
        return subdomain, domain, tld

def extract_features(url: str) -> dict:
    """
    Extracts 40 numerical features from a URL.
    Returns a dictionary of feature names and values.
    """
    # 1. Parse URL with urllib
    parsed = urlparse(url)
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path
    query = parsed.query
    
    # Clean host (remove port if present)
    host = netloc.split(':')[0]
    
    # Parse subdomain, domain, tld
    subdomain, domain_name, tld = parse_url_parts(url)
    
    # Feature calculations
    url_len = len(url)
    domain_len = len(host)
    path_len = len(path)
    query_len = len(query)
    
    dot_count = url.count('.')
    hyphen_count = url.count('-')
    underline_count = url.count('_')
    slash_count = url.count('/')
    question_count = url.count('?')
    equal_count = url.count('=')
    at_count = url.count('@')
    percent_count = url.count('%')
    
    # Check IP presence in domain
    ip_presence = 1 if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', host) else 0
    if not ip_presence:
        ip_presence = 1 if ":" in host and len(host.replace(":", "")) > 8 else 0  # Simple IPv6 check
        
    dash_in_domain = 1 if '-' in domain_name else 0
    shortening_service = 1 if host in SHORTENERS or any(s in host for s in [".bit.ly", ".tinyurl", ".rebrand.ly"]) else 0
    https_presence = 1 if scheme == "https" else 0
    
    # Digit character counts
    digits_in_url = sum(c.isdigit() for c in url)
    digit_ratio = digits_in_url / url_len if url_len > 0 else 0
    
    # Alphabetic counts
    letters_in_url = sum(c.isalpha() for c in url)
    lowercase_count = sum(c.islower() for c in url)
    uppercase_count = sum(c.isupper() for c in url)
    
    vowels = set("aeiouAEIOU")
    vowel_count = sum(c in vowels for c in url)
    consonant_count = letters_in_url - vowel_count
    vowel_consonant_ratio = vowel_count / (consonant_count + 1)
    
    # Subdomain features
    subdomain_count = len(subdomain.split('.')) if subdomain else 0
    subdomain_len = len(subdomain)
    subdomain_digits = sum(c.isdigit() for c in subdomain) if subdomain else 0
    subdomain_digit_ratio = subdomain_digits / subdomain_len if subdomain_len > 0 else 0
    
    # Suspicious details
    tld_suspicious = 1 if tld in SUSPICIOUS_TLDS else 0
    tld_count = host.count('.')
    port_presence = 1 if ":" in netloc else 0
    
    # Path & Query counts
    double_slash_path = 1 if '//' in path else 0
    query_param_count = len(re.split(r'[&;]', query)) if query else 0
    
    # Suspicious keywords count in full URL
    suspicious_keyword_count = sum(1 for kw in SUSPICIOUS_KEYWORDS if kw in url.lower())
    
    # Tokens split
    domain_tokens = len(re.split(r'[\.\-]', domain_name)) if domain_name else 0
    path_tokens = len(re.split(r'[/\-_]', path)) if path else 0
    
    # Entropy of domain name
    domain_entropy = calculate_entropy(host)
    
    # Brand spoofing (checks if domain contains brand name typos)
    brand_spoofing = 0
    for brand in POPULAR_BRANDS:
        if brand in domain_name:
            if domain_name != brand:
                brand_spoofing = 1  # Contains brand but isn't exactly the brand (e.g. login-paypal.com)
                break
        else:
            # Check Levenshtein distance for close matches
            if len(domain_name) >= 4 and abs(len(domain_name) - len(brand)) <= 2:
                dist = levenshtein_distance(domain_name, brand)
                if 1 <= dist <= 2:
                    brand_spoofing = 1
                    break
                    
    # Special characters (not alphanumeric, dot, slash, question, equals, hyphens, under)
    special_char_count = sum(1 for c in url if not c.isalnum() and c not in ['.', '/', '?', '=', '-', '_', ':', '&', ';', '%'])
    non_alphanumeric_ratio = special_char_count / url_len if url_len > 0 else 0
    
    # Protocol presence in domain part (e.g. http-paypal.com)
    protocol_in_domain = 1 if "http" in domain_name or "https" in domain_name else 0
    
    # TLD position indicator (a basic structural check)
    tld_position = url.lower().find("." + tld) if tld else -1
    
    features = {
        "url_length": float(url_len),
        "domain_length": float(domain_len),
        "path_length": float(path_len),
        "query_length": float(query_len),
        "subdomain_count": float(subdomain_count),
        "dot_count": float(dot_count),
        "hyphen_count": float(hyphen_count),
        "underline_count": float(underline_count),
        "slash_count": float(slash_count),
        "question_count": float(question_count),
        "equal_count": float(equal_count),
        "at_count": float(at_count),
        "percent_count": float(percent_count),
        "dash_in_domain": float(dash_in_domain),
        "ip_presence": float(ip_presence),
        "shortening_service": float(shortening_service),
        "https_presence": float(https_presence),
        "digit_count": float(digits_in_url),
        "digit_ratio": float(digit_ratio),
        "alphabet_count": float(letters_in_url),
        "vowel_count": float(vowel_count),
        "consonant_count": float(consonant_count),
        "vowel_consonant_ratio": float(vowel_consonant_ratio),
        "uppercase_count": float(uppercase_count),
        "lowercase_count": float(lowercase_count),
        "subdomain_length": float(subdomain_len),
        "subdomain_digit_ratio": float(subdomain_digit_ratio),
        "tld_suspicious": float(tld_suspicious),
        "tld_count": float(tld_count),
        "port_presence": float(port_presence),
        "double_slash_path": float(double_slash_path),
        "query_param_count": float(query_param_count),
        "suspicious_keyword_count": float(suspicious_keyword_count),
        "domain_token_count": float(domain_tokens),
        "path_token_count": float(path_tokens),
        "domain_entropy": float(domain_entropy),
        "brand_spoofing": float(brand_spoofing),
        "special_char_count": float(special_char_count),
        "non_alphanumeric_ratio": float(non_alphanumeric_ratio),
        "protocol_in_domain": float(protocol_in_domain)
    }
    
    return features
