import os
import sys
import pytest

# Add backend directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.utils.url_normalizer import validate_url, normalize_url, extract_domain
from ml.feature_extractor import extract_features
from ml.predict import predict_url
from app.services.dns_lookup import get_whois_info

def test_url_validation():
    # Valid URLs
    assert validate_url("google.com") is True
    assert validate_url("http://google.com") is True
    assert validate_url("https://sub.domain.com/path?q=123") is True
    assert validate_url("192.168.1.1") is True
    
    # Invalid URLs
    assert validate_url("") is False
    assert validate_url("not_a_url") is False

def test_url_normalization():
    assert normalize_url("google.com") == "http://google.com"
    assert normalize_url("HTTPS://GOOGLE.COM/") == "https://google.com/"
    assert normalize_url("  http://sub.domain.com/path?a=1&b=2  ") == "http://sub.domain.com/path?a=1&b=2"

def test_extract_domain():
    assert extract_domain("https://sub.domain.com/path") == "sub.domain.com"
    assert extract_domain("google.com") == "google.com"
    assert extract_domain("http://192.168.1.1:8080/index.html") == "192.168.1.1"

def test_feature_extraction():
    url = "https://login-paypal-security-update.com/login.php?user=test"
    features = extract_features(url)
    
    assert isinstance(features, dict)
    assert len(features) == 40
    assert features["https_presence"] == 1.0
    assert features["digit_count"] == 0.0
    assert features["suspicious_keyword_count"] >= 2.0  # login, paypal, secure, update

def test_ml_prediction_bounds():
    url = "https://google.com"
    prob = predict_url(url)
    assert 0.0 <= prob <= 1.0
