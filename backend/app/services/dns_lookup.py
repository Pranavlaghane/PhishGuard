import socket
import ssl
import re
from datetime import datetime
from urllib.parse import urlparse

def get_ssl_info(hostname: str, timeout: float = 3.0) -> dict:
    """
    Checks if a hostname supports SSL and retrieves certificate information.
    """
    context = ssl.create_default_context()
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED
    
    result = {
        "valid": False,
        "issuer": "Unknown",
        "expiry_date": None,
        "days_to_expiry": None,
        "error": None
    }
    
    try:
        # Resolve IP to confirm connectivity
        socket.gethostbyname(hostname)
        
        with socket.create_connection((hostname, 443), timeout=timeout) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                
                # Issuer extraction
                issuer_dict = dict(x[0] for x in cert.get('issuer', []))
                issuer = issuer_dict.get('commonName', issuer_dict.get('organizationName', 'Unknown'))
                
                # Expiry date parsing
                # Format: 'Nov 20 23:59:59 2026 GMT'
                not_after_str = cert.get('notAfter')
                if not_after_str:
                    try:
                        expiry_date = datetime.strptime(not_after_str, '%b %d %H:%M:%S %Y %Z')
                        result["expiry_date"] = expiry_date.strftime('%Y-%m-%d %H:%M:%S')
                        
                        delta = expiry_date - datetime.utcnow()
                        result["days_to_expiry"] = delta.days
                        result["valid"] = delta.days > 0
                    except Exception as parse_err:
                        print(f"Error parsing SSL date: {parse_err}")
                
                result["issuer"] = issuer
    except socket.gaierror:
        result["error"] = "DNS Resolution Failed"
    except socket.timeout:
        result["error"] = "Connection Timeout"
    except ssl.SSLError as ssl_err:
        result["error"] = f"SSL Handshake Failed ({ssl_err.reason if hasattr(ssl_err, 'reason') else ssl_err})"
    except Exception as e:
        result["error"] = str(e)
        
    return result

def query_raw_whois(domain: str, whois_server: str = "whois.iana.org", timeout: float = 3.0) -> str:
    """
    Sends a query to a WHOIS server on port 43 and returns the raw response text.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(timeout)
            s.connect((whois_server, 43))
            s.sendall(f"{domain}\r\n".encode("utf-8"))
            
            response = []
            while True:
                data = s.recv(4096)
                if not data:
                    break
                response.append(data.decode("utf-8", errors="ignore"))
            return "".join(response)
    except Exception as e:
        print(f"WHOIS socket error ({whois_server}): {e}")
        return ""

def get_whois_info(domain: str) -> dict:
    """
    Performs a lightweight, recursive WHOIS query for a domain.
    1. Queries whois.iana.org to discover the TLD WHOIS server.
    2. Queries the discovered TLD WHOIS server.
    3. Parses creation date, expiry date, and registrar.
    """
    result = {
        "registrar": "Unknown",
        "creation_date": None,
        "expiry_date": None,
        "age_days": None,
        "raw_whois": ""
    }
    
    # Simple regex to filter domain (e.g. strip subdomains)
    parts = domain.split('.')
    if len(parts) >= 2:
        # e.g. google.com or co.uk
        # For simple domains, keep last 2 parts. If it has a multi-part suffix like .co.uk, keep 3 parts if needed.
        if len(parts) > 2 and parts[-2] in ["co", "com", "org", "gov", "net", "edu"]:
            query_domain = ".".join(parts[-3:])
        else:
            query_domain = ".".join(parts[-2:])
    else:
        query_domain = domain
        
    # Step 1: Query IANA to find the authoritative WHOIS server
    iana_response = query_raw_whois(query_domain, "whois.iana.org")
    if not iana_response:
        return result
        
    # Extract WHOIS server from response (e.g. "refer: whois.verisign-grs.com")
    refer_match = re.search(r'^refer:\s*(\S+)', iana_response, re.MULTILINE | re.IGNORECASE)
    tld_server = refer_match.group(1) if refer_match else None
    
    if not tld_server:
        # Fallback based on common suffixes if IANA didn't return refer
        suffix = query_domain.split('.')[-1]
        if suffix == "com" or suffix == "net":
            tld_server = "whois.verisign-grs.com"
        elif suffix == "org":
            tld_server = "whois.pir.org"
        else:
            # Try to query IANA server directly as fallback
            tld_server = "whois.iana.org"
            
    # Step 2: Query TLD server
    raw_response = query_raw_whois(query_domain, tld_server)
    if not raw_response:
        # Try IANA as absolute fallback
        raw_response = iana_response
        
    result["raw_whois"] = raw_response[:2000] # Cap raw output
    
    # Step 3: Parse WHOIS fields using common regex patterns
    # Registrar patterns
    registrar_match = re.search(r'Registrar:\s*(.*)', raw_response, re.IGNORECASE)
    if not registrar_match:
        registrar_match = re.search(r'Registrar Name:\s*(.*)', raw_response, re.IGNORECASE)
    if registrar_match:
        result["registrar"] = registrar_match.group(1).strip()
        
    # Dates patterns
    creation_match = re.search(r'(Creation Date|Created On|Registration Date|Registered On):\s*(\S+)', raw_response, re.IGNORECASE)
    if creation_match:
        result["creation_date"] = parse_whois_date(creation_match.group(2).strip())
        
    expiry_match = re.search(r'(Registry Expiry Date|Expiration Date|Expiry Date|Expires On):\s*(\S+)', raw_response, re.IGNORECASE)
    if expiry_match:
        result["expiry_date"] = parse_whois_date(expiry_match.group(2).strip())
        
    # Calculate age
    if result["creation_date"]:
        try:
            created = datetime.strptime(result["creation_date"], "%Y-%m-%d")
            delta = datetime.utcnow() - created
            result["age_days"] = delta.days
        except Exception:
            pass
            
    return result

def parse_whois_date(date_str: str) -> str:
    """
    Cleans up WHOIS date strings and returns in format YYYY-MM-DD.
    Handles ISO dates (e.g. 1997-09-15T04:00:00Z) and standard date strings.
    """
    # Remove time portion if present
    date_part = date_str.split('T')[0]
    date_part = re.split(r'\s+', date_part)[0]
    
    # Try parsing YYYY-MM-DD
    try:
        dt = datetime.strptime(date_part, "%Y-%m-%d")
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        pass
        
    # Try parsing DD-MM-YYYY or DD.MM.YYYY
    for fmt in ["%d-%m-%Y", "%d.%m.%y", "%d/%m/%Y"]:
        try:
            dt = datetime.strptime(date_part, fmt)
            return dt.strftime("%Y-%m-%d")
        except ValueError:
            pass
            
    # Try to extract just a YYYY-MM-DD substring
    match = re.search(r'(\d{4})[-/.](\d{2})[-/.](\d{2})', date_str)
    if match:
        return f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
        
    return date_str # Return raw if unable to clean
