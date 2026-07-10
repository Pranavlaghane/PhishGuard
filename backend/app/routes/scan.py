from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, HttpUrl
from typing import List, Optional
from datetime import datetime

from app.utils.url_normalizer import validate_url, normalize_url, extract_domain
from app.services.dns_lookup import get_whois_info, get_ssl_info
from app.services.threat_intel import get_virustotal_report, get_phishtank_report
from ml.predict import predict_url

router = APIRouter()

class ScanRequest(BaseModel):
    url: str

class DomainDetails(BaseModel):
    domain: str
    registrar: str
    creation_date: Optional[str] = None
    expiry_date: Optional[str] = None
    age_days: Optional[int] = None
    ssl_valid: bool
    ssl_issuer: str
    ssl_expiry: Optional[str] = None
    ssl_days_left: Optional[int] = None
    ssl_error: Optional[str] = None

class ThreatIntelReport(BaseModel):
    virustotal_detections: int
    virustotal_total: int
    virustotal_link: Optional[str] = None
    phishtank_flagged: bool

class ScanResponse(BaseModel):
    url: str
    normalized_url: str
    verdict: str          # "Safe", "Suspicious", "Phishing"
    risk_level: str       # "Low", "Medium", "High"
    confidence_score: float # Percentage 0-100
    ml_probability: float  # 0-1
    reasons: List[str]
    domain_info: DomainDetails
    threat_intel: ThreatIntelReport
    security_recommendations: List[str]
    timestamp: str

@router.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}

@router.get("/version", status_code=status.HTTP_200_OK)
def version_check():
    return {"version": "1.0.0", "name": "PhishGuard AI Detection Core"}

@router.post("/scan", response_model=ScanResponse, status_code=status.HTTP_200_OK)
def scan_url_endpoint(payload: ScanRequest):
    raw_url = payload.url.strip()
    
    # 1. Validate URL format
    if not validate_url(raw_url):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Invalid URL format. Please enter a valid URL (e.g. example.com or https://example.com)."
        )
        
    # 2. Normalize URL and extract domain
    norm_url = normalize_url(raw_url)
    domain = extract_domain(norm_url)
    
    # 3. Dynamic WHOIS and SSL lookups
    whois_info = get_whois_info(domain)
    ssl_info = get_ssl_info(domain)
    
    # 4. Threat Intel Lookups
    vt_report = get_virustotal_report(norm_url)
    pt_report = get_phishtank_report(norm_url)
    
    # 5. Machine Learning Prediction
    ml_prob = predict_url(norm_url)
    
    # 6. Decision Engine & Heuristics Analysis
    reasons = []
    
    # ML indicators
    if ml_prob >= 0.75:
        reasons.append(f"Machine learning model flagged suspicious URL structure with {ml_prob * 100:.1f}% confidence.")
    elif ml_prob >= 0.40:
        reasons.append(f"Machine learning model detected moderately suspicious patterns ({ml_prob * 100:.1f}% risk).")
        
    # Threat Intel indicators
    vt_det = vt_report.get("detections", 0)
    vt_tot = vt_report.get("total_engines", 0)
    if vt_det >= 3:
        reasons.append(f"VirusTotal threat feeds flagged this website (detected by {vt_det}/{vt_tot} security vendors).")
    elif vt_det > 0:
        reasons.append(f"VirusTotal: Flagged by {vt_det} scanning engine(s).")
        
    if pt_report.get("is_phishing", False):
        reasons.append("PhishTank database currently lists this URL as an active phishing website.")
        
    # Domain age indicators
    age = whois_info.get("age_days")
    if age is not None:
        if age < 30:
            reasons.append(f"Domain is extremely new (registered {age} days ago). Phishing sites are frequently registered and discarded within a month.")
        elif age < 180:
            reasons.append(f"Domain is relatively new (registered {age} days ago, under 6 months).")
            
    # SSL indicators
    if norm_url.startswith("http://"):
        reasons.append("Connection is unencrypted (HTTP). Secure sites use HTTPS to encrypt login details and sensitive credentials.")
    elif not ssl_info.get("valid", False):
        ssl_err = ssl_info.get("error", "Invalid certificate")
        reasons.append(f"SSL certificate issue detected: {ssl_err}.")
        
    # URL keyword heuristics (not caught in ML probability, or as reinforcing reasons)
    url_lower = norm_url.lower()
    suspicious_keywords_found = [kw for kw in ["login", "signin", "verify", "update", "paypal", "banking", "secure", "ebay", "amazon", "netflix"] if kw in url_lower]
    if suspicious_keywords_found:
        # Check if it is a major legitimate domain
        major_trusted = any(brand in domain for brand in ["google.com", "github.com", "microsoft.com", "apple.com", "facebook.com", "amazon.com", "paypal.com", "netflix.com"])
        if not major_trusted:
            reasons.append(f"URL path/domain contains highly suspicious keyword(s): {', '.join(suspicious_keywords_found)}.")
            
    # Determine Final Verdict
    # Points System:
    # Phishing Threshold >= 70, Suspicious Threshold >= 30
    points = 0
    
    # ML contribution
    points += int(ml_prob * 100)
    
    # Threat Intel contribution
    if vt_det >= 3:
        points += 80
    elif vt_det > 0:
        points += 30
        
    if pt_report.get("is_phishing", False):
        points += 90
        
    # SSL and Age contribution
    if norm_url.startswith("http://"):
        points += 15
    elif not ssl_info.get("valid", False):
        points += 20
        
    if age is not None and age < 30:
        points += 40
    elif age is not None and age < 180:
        points += 15
        
    # Cap points at 100
    points = min(points, 100)
    
    # Verdict logic
    if points >= 70 or vt_det >= 3 or pt_report.get("is_phishing", False):
        verdict = "Phishing"
        risk_level = "High"
        # Ensure we have at least one explanation reason
        if not reasons:
            reasons.append("Multiple structural and behavioral flags indicate phishing activity.")
    elif points >= 30:
        verdict = "Suspicious"
        risk_level = "Medium"
        if not reasons:
            reasons.append("Several characteristics correspond to suspicious or untrustworthy websites.")
    else:
        verdict = "Safe"
        risk_level = "Low"
        if not reasons:
            reasons.append("No phishing indicators or threats were detected by our ML and API checks.")
            
    # Security Recommendations
    recommendations = []
    if verdict == "Phishing":
        recommendations.extend([
            "CRITICAL: Do NOT enter any personal details, passwords, or credit card numbers on this website.",
            "Do NOT download any attachments or click any files hosted on this page.",
            "Report this page to Google Safe Browsing and your organization's IT security team.",
            "Close this browser tab immediately to protect your device."
        ])
    elif verdict == "Suspicious":
        recommendations.extend([
            "Exercise caution: Verify the domain name carefully (e.g. check for typos like paypa1.com).",
            "Avoid signing in or submitting personal data unless you are absolutely sure of the site's legitimacy.",
            "Ensure you have Two-Factor Authentication (2FA) enabled on your primary accounts."
        ])
    else:
        recommendations.extend([
            "This URL appears safe to visit, but always check the address bar to ensure you are on the intended domain.",
            "Make sure your web browser and antivirus software are updated to their latest versions."
        ])
        
    # Response compilation
    domain_details = DomainDetails(
        domain=domain,
        registrar=whois_info.get("registrar", "Unknown"),
        creation_date=whois_info.get("creation_date"),
        expiry_date=whois_info.get("expiry_date"),
        age_days=whois_info.get("age_days"),
        ssl_valid=ssl_info.get("valid", False),
        ssl_issuer=ssl_info.get("issuer", "Unknown"),
        ssl_expiry=ssl_info.get("expiry_date"),
        ssl_days_left=ssl_info.get("days_to_expiry"),
        ssl_error=ssl_info.get("error")
    )
    
    threat_intel = ThreatIntelReport(
        virustotal_detections=vt_det,
        virustotal_total=vt_tot,
        virustotal_link=vt_report.get("permalink"),
        phishtank_flagged=pt_report.get("is_phishing", False)
    )
    
    response = ScanResponse(
        url=raw_url,
        normalized_url=norm_url,
        verdict=verdict,
        risk_level=risk_level,
        confidence_score=float(points),
        ml_probability=ml_prob,
        reasons=reasons,
        domain_info=domain_details,
        threat_intel=threat_intel,
        security_recommendations=recommendations,
        timestamp=datetime.utcnow().isoformat()
    )
    
    return response
