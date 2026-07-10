import os
import sys
import unittest

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.utils.url_normalizer import validate_url, normalize_url, extract_domain
from ml.feature_extractor import extract_features
from ml.predict import predict_url

class TestPhishGuardCore(unittest.TestCase):
    
    def test_url_validation(self):
        self.assertTrue(validate_url("google.com"))
        self.assertTrue(validate_url("http://google.com"))
        self.assertTrue(validate_url("https://sub.domain.com/path?q=123"))
        self.assertTrue(validate_url("192.168.1.1"))
        
        self.assertFalse(validate_url(""))
        self.assertFalse(validate_url("not_a_url"))

    def test_url_normalization(self):
        self.assertEqual(normalize_url("google.com"), "http://google.com")
        self.assertEqual(normalize_url("HTTPS://GOOGLE.COM/"), "https://google.com/")
        self.assertEqual(normalize_url("  http://sub.domain.com/path?a=1&b=2  "), "http://sub.domain.com/path?a=1&b=2")

    def test_extract_domain(self):
        self.assertEqual(extract_domain("https://sub.domain.com/path"), "sub.domain.com")
        self.assertEqual(extract_domain("google.com"), "google.com")
        self.assertEqual(extract_domain("http://192.168.1.1:8080/index.html"), "192.168.1.1")

    def test_feature_extraction(self):
        url = "https://login-paypal-security-update.com/login.php?user=test"
        features = extract_features(url)
        
        self.assertIsInstance(features, dict)
        self.assertEqual(len(features), 40)
        self.assertEqual(features["https_presence"], 1.0)
        self.assertEqual(features["digit_count"], 0.0)
        self.assertTrue(features["suspicious_keyword_count"] >= 2.0)

    def test_ml_prediction_bounds(self):
        url = "https://google.com"
        prob = predict_url(url)
        self.assertTrue(0.0 <= prob <= 1.0)
        print(f"ML probability for google.com: {prob * 100:.2f}%")

if __name__ == "__main__":
    unittest.main()
