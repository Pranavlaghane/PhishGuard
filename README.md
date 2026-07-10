# PhishGuard AI – Intelligent Phishing URL Detection System

**PhishGuard AI** is a web-based cybersecurity application that evaluates target URLs in real-time. It analyzes domain parameters, SSL configurations, threat intelligence reports, and URL structures using a custom Machine Learning model to determine if a website is **Safe**, **Suspicious**, or **Phishing**.

The application features a sleek dark-themed visual dashboard with magenta and purple accents inspired by high-end design aesthetics.

---

## Technical Architecture

```text
                        User
                          │
                          ▼
                  React UI (Vite)
                          │
                    REST API Call
                          │
                          ▼
                   FastAPI Backend
                          │
      ┌───────────────────┼───────────────────┐
      │                   │                   │
      ▼                   ▼                   ▼
URL Feature Engine   ML Prediction    Threat Intelligence
  (40 Features)    (Random Forest)     (VirusTotal, etc.)
      │                   │                   │
      └───────────────────┼───────────────────┘
                          ▼
                   Decision Engine
                          ▼
                    JSON Response
```

---

## Key Features

1. **Analytical Heuristic Scanner**: Parses URLs for 40 structural, protocol, and keyword features.
2. **Machine Learning Classifier**: Integrates a trained **Random Forest Classifier** (`model.pkl`) to predict phishing probability.
3. **Dynamic Domain Analysis**: Runs socket queries on port 43 (WHOIS) and 443 (SSL/TLS) for domain registration dates, registrar, certificate validity, and issuer.
4. **Threat Intelligence Feeds**: Integrates with VirusTotal and PhishTank lookup engines.
5. **Contextual Security Directives**: Recommends customized guidance depending on the URL threat severity level.

---

## Project Structure

```text
phishguard-ai/
├── frontend/                     # React App (Vite-based)
│   ├── public/
│   │   └── background.png        # Fluid splash neon background asset
│   ├── src/
│   │   ├── components/           # Navigation, Hero, ScanForm, MetricGauge, etc.
│   │   ├── pages/                # Home, About, Contact pages
│   │   ├── index.css             # Glassmorphism & custom tailwind styling
│   │   └── main.jsx              # Vite entry point
│   ├── tailwind.config.js        # Accent purple/magenta config
│   └── package.json
│
├── backend/                      # Python FastAPI application
│   ├── app/
│   │   ├── routes/scan.py        # /scan, /health, /version routes
│   │   ├── services/dns_lookup.py# Socket WHOIS & SSL lookup services
│   │   ├── services/threat_intel.py# VirusTotal & PhishTank integration
│   │   ├── utils/url_normalizer.py# URL formatting & check functions
│   │   └── config/settings.py    # Configuration and API key loader
│   ├── ml/
│   │   ├── feature_extractor.py  # 40-feature extraction module
│   │   ├── train.py              # Synthetic URL dataset training engine
│   │   ├── predict.py            # Prediction wrapper loading model.pkl
│   │   └── model.pkl             # Serialized Random Forest model
│   ├── tests/
│   │   └── verify_backend.py     # Built-in unit tests verifying core logic
│   ├── requirements.txt          # Python dependencies
│   ├── run.py                    # Training check + server launch wrapper
│   └── .env                      # Environment configurations (API Keys)
│
└── README.md
```

---

## How to Get Started

### Prerequisites
- Python 3.11+
- Node.js v18+ and npm

---

### Step 1: Start the Backend Server

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the startup script. It will automatically check for `model.pkl`, train the model if it is missing, and launch the development server on `http://127.0.0.1:8000`:
   ```bash
   python run.py
   ```
   *(Optionally, you can run tests using `python tests/verify_backend.py` to confirm everything is running correctly.)*

---

### Step 2: Start the Frontend Application

1. Navigate to the frontend directory:
   ```bash
   cd ../frontend
   ```
2. Install Node modules:
   ```bash
   npm install
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```
4. Open your browser and navigate to the address shown in the terminal (typically `http://localhost:5173`).

---

## Threat Intelligence Keys (Optional)

To configure active threat intelligence, create a `.env` file in the `backend/` folder and supply your VirusTotal API key:

```env
VIRUSTOTAL_API_KEY=your_virustotal_api_key_here
```

If no key is configured, the application falls back to a simulated mock provider based on URL keyword heuristics, keeping the dashboard fully functional for demonstrations.
