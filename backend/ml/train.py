import os
import pickle
import random
import sys
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Add backend directory to path so we can import feature_extractor
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ml.feature_extractor import extract_features, POPULAR_BRANDS, SUSPICIOUS_TLDS, SUSPICIOUS_KEYWORDS, SHORTENERS

# Set random seed for reproducibility
random.seed(42)

def generate_legitimate_urls(count=5000):
    """Generates synthetic legitimate-looking URLs."""
    base_domains = [
        "google.com", "github.com", "microsoft.com", "stackoverflow.com", "youtube.com",
        "wikipedia.org", "yahoo.com", "reddit.com", "medium.com", "amazon.com",
        "apple.com", "linkedin.com", "zoom.us", "dropbox.com", "slack.com",
        "spotify.com", "canva.com", "netflix.com", "paypal.com", "chase.com"
    ]
    
    subdomains = ["www", "api", "blog", "mail", "dev", "support", "docs", "app", ""]
    paths = [
        "", "/", "/search", "/profile/settings", "/about-us", "/docs/api/v1/endpoints",
        "/help/center/articles", "/categories/tech/articles", "/download/installer.exe",
        "/pricing", "/enterprise/solutions", "/contact-sales", "/images/logo.png"
    ]
    query_templates = [
        "", "?q=cybersecurity&src=nav", "?id={id}&category=security", 
        "?page={page}&limit=20&sort=desc", "?utm_source=newsletter&utm_medium=email"
    ]
    
    urls = []
    for _ in range(count):
        sub = random.choice(subdomains)
        domain = random.choice(base_domains)
        path = random.choice(paths)
        query = random.choice(query_templates).format(id=random.randint(1000, 9999), page=random.randint(1, 10))
        
        domain_part = f"{sub}.{domain}" if sub else domain
        url = f"https://{domain_part}{path}{query}"
        urls.append(url)
        
    return urls

def generate_phishing_urls(count=5000):
    """Generates synthetic phishing/suspicious-looking URLs."""
    subdomains = [
        "login", "signin", "verify-account", "secure-banking", "update-credentials", 
        "billing-details", "paypal-security", "chase-login", "netflix-members", "wallets-connect"
    ]
    
    legit_domains_as_keywords = ["paypal", "chase", "netflix", "amazon", "apple", "microsoft", "google"]
    
    suspicious_words = [
        "free-gift", "claim-bonus", "lottery-win", "suspended-account", "security-alert",
        "verification-required", "account-reactivation", "crypto-airdrop", "metamask-auth"
    ]
    
    paths = [
        "/login.php", "/signin.html", "/verify.php", "/update-info/", "/secure-session-auth/",
        "/account-recovery/webscr", "/wp-content/uploads/secure/", "/cgi-bin/login.cgi", "/wallet.html"
    ]
    
    urls = []
    
    # 1. IP address based URLs (approx 15%)
    ip_count = int(count * 0.15)
    for _ in range(ip_count):
        ip = f"{random.randint(1, 254)}.{random.randint(0, 254)}.{random.randint(0, 254)}.{random.randint(1, 254)}"
        path = random.choice(paths)
        query = f"?id={random.randint(10000, 99999)}&auth={random.choice(['true', '1', 'session'])}"
        urls.append(f"http://{ip}{path}{query}")
        
    # 2. Spoofed brands / Typosquatting (approx 40%)
    spoof_count = int(count * 0.40)
    for _ in range(spoof_count):
        brand = random.choice(legit_domains_as_keywords)
        prefix = random.choice(["secure-", "login-", "update-", "verify-", "mail-", ""])
        suffix = random.choice(["-billing", "-support", "-security", "-login", "-update", "-center", ""])
        # ensure we don't accidentally generate the exact legit brand domain
        if not prefix and not suffix:
            prefix = "secure-"
            
        tld = random.choice(list(SUSPICIOUS_TLDS) + ["com", "net", "org"])
        domain = f"{prefix}{brand}{suffix}.{tld}"
        
        path = random.choice(paths)
        query = f"?token={random.getrandbits(64)}"
        urls.append(f"http://{domain}{path}{query}")
        
    # 3. Suspicious TLDs / Keywords (approx 35%)
    susp_count = int(count * 0.35)
    for _ in range(susp_count):
        word1 = random.choice(suspicious_words)
        word2 = random.choice(SUSPICIOUS_KEYWORDS)
        tld = random.choice(list(SUSPICIOUS_TLDS))
        
        domain = f"{word1}-{word2}.{tld}"
        path = random.choice(paths)
        urls.append(f"http://{domain}{path}")
        
    # 4. Shorteners & @ Symbols in URL (approx 10%)
    at_count = count - (ip_count + spoof_count + susp_count)
    for _ in range(at_count):
        short = random.choice(list(SHORTENERS))
        # Simulated @ symbol phishing path: legit.com@phishing.com/login
        legit_part = random.choice(["paypal.com", "chase.com", "netflix.com"])
        target_part = f"secure-{random.choice(SUSPICIOUS_KEYWORDS)}.{random.choice(list(SUSPICIOUS_TLDS))}"
        urls.append(f"http://{legit_part}@{target_part}/login")
        
    return urls

def main():
    print("Generating synthetic URL datasets...")
    legit_urls = generate_legitimate_urls(5000)
    phish_urls = generate_phishing_urls(5000)
    
    print(f"Generated {len(legit_urls)} Legitimate and {len(phish_urls)} Phishing URLs.")
    
    data = []
    labels = []
    
    print("Extracting features from URLs (this may take a few seconds)...")
    for url in legit_urls:
        features = extract_features(url)
        data.append(features)
        labels.append(0) # 0 = Legitimate / Safe
        
    for url in phish_urls:
        features = extract_features(url)
        data.append(features)
        labels.append(1) # 1 = Phishing
        
    df = pd.DataFrame(data)
    X = df
    y = pd.Series(labels)
    
    print("Dataset feature dimensions:", X.shape)
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print("Training Random Forest Classifier...")
    model = RandomForestClassifier(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=["Safe", "Phishing"]))
    
    # Feature Importances
    importances = model.feature_importances_
    feat_importances = pd.Series(importances, index=X.columns)
    print("\nTop 10 Feature Importances:")
    print(feat_importances.nlargest(10))
    
    # Save the model
    os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__))), exist_ok=True)
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "model.pkl")
    
    print(f"\nSaving model to {model_path}...")
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
        
    print("Model saved successfully!")

if __name__ == "__main__":
    main()
