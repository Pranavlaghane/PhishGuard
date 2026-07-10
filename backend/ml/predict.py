import os
import pickle
import sys

# Ensure backend directory is in the path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.feature_extractor import extract_features

MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.pkl")
_model = None

def get_model():
    """Lazy loader for the pickled Random Forest model."""
    global _model
    if _model is None:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(
                f"Model file not found at {MODEL_PATH}. Please run the training script backend/ml/train.py first."
            )
        with open(MODEL_PATH, "rb") as f:
            _model = pickle.load(f)
    return _model

def predict_url(url: str) -> float:
    """
    Extracts features from the URL and predicts the probability that it is phishing.
    Returns: float (probability of phishing between 0.0 and 1.0).
    """
    try:
        model = get_model()
        features = extract_features(url)
        
        # Convert features dictionary to a format scikit-learn accepts (pandas DataFrame with 1 row)
        import pandas as pd
        df = pd.DataFrame([features])
        
        # predict_proba returns [prob_safe, prob_phishing]
        probabilities = model.predict_proba(df)[0]
        # Probability of phishing is index 1
        return float(probabilities[1])
    except FileNotFoundError:
        # Fallback if model.pkl hasn't been compiled yet: simple heuristic fallback
        print("Warning: model.pkl not found! Using fallback heuristics.")
        return predict_fallback_heuristics(url)
    except Exception as e:
        print(f"Error during ML prediction: {e}")
        return predict_fallback_heuristics(url)

def predict_fallback_heuristics(url: str) -> float:
    """A basic heuristic fallback if model.pkl is missing or errors out."""
    url_lower = url.lower()
    score = 0.1
    
    # Check suspicious keywords
    for keyword in ["login", "signin", "verify", "update", "paypal", "secure", "bank", "account"]:
        if keyword in url_lower:
            score += 0.2
            
    # Check IP address
    if re.match(r'https?://\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', url_lower):
        score += 0.4
        
    # Check HTTPS
    if not url_lower.startswith("https"):
        score += 0.15
        
    # Check long URL
    if len(url) > 80:
        score += 0.15
        
    return min(score, 0.99)
