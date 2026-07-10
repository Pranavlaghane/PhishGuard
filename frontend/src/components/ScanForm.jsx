import React, { useState, useEffect } from 'react';

export default function ScanForm({ onScanStart, onScanSuccess, onScanError }) {
  const [urlInput, setUrlInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [loadingStep, setLoadingStep] = useState(0);

  const loadingMessages = [
    "Normalizing target URL format...",
    "Extracting 40 structural and semantic features...",
    "Contacting VirusTotal & PhishTank threat intel APIs...",
    "Querying DNS, SSL, and WHOIS domain registries...",
    "Feeding features to Random Forest prediction engine...",
    "Decision engine compiling final safety verdict..."
  ];

  useEffect(() => {
    let interval;
    if (loading) {
      interval = setInterval(() => {
        setLoadingStep((prev) => (prev < loadingMessages.length - 1 ? prev + 1 : prev));
      }, 900);
    } else {
      setLoadingStep(0);
    }
    return () => clearInterval(interval);
  }, [loading]);

  const examples = [
    { label: 'Google (Safe)', url: 'https://www.google.com' },
    { label: 'PayPal Spoof (Phishing)', url: 'http://secure-update-paypal-support-verify.com/login.php' },
    { label: 'Suspicious TLD', url: 'http://free-gift-card.xyz' }
  ];

  const handleSubmit = async (e) => {
    if (e) e.preventDefault();
    if (!urlInput.trim()) return;

    setLoading(true);
    onScanStart();

    try {
      const response = await fetch('http://127.0.0.1:8000/api/scan', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: urlInput }),
      });

      if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || 'Failed to complete URL scan.');
      }

      const data = await response.json();
      // Add a tiny delay to allow the decision engine step animation to feel smooth
      setTimeout(() => {
        onScanSuccess(data);
        setLoading(false);
      }, 600);
    } catch (err) {
      onScanError(err.message);
      setLoading(false);
    }
  };

  const handleExampleClick = (url) => {
    setUrlInput(url);
  };

  return (
    <div className="w-full max-w-2xl mx-auto px-4">
      {/* Scan Card */}
      <div className="glass-panel rounded-2xl p-6 md:p-8 shadow-glow-purple border-white/10 relative overflow-hidden">
        {/* Decorative corner glows */}
        <div className="absolute top-0 right-0 w-32 h-32 bg-primary/10 rounded-full blur-2xl pointer-events-none"></div>
        <div className="absolute bottom-0 left-0 w-32 h-32 bg-accent/10 rounded-full blur-2xl pointer-events-none"></div>

        {!loading ? (
          <form onSubmit={handleSubmit} className="space-y-6 relative z-10">
            <div className="space-y-2">
              <label htmlFor="url" className="block text-sm font-semibold text-slate-300">
                Scan URL for Phishing Indicators
              </label>
              <div className="flex flex-col sm:flex-row gap-3">
                <input
                  id="url"
                  type="text"
                  placeholder="Paste URL here (e.g. paypal-security-update.com)"
                  value={urlInput}
                  onChange={(e) => setUrlInput(e.target.value)}
                  className="flex-1 px-4 py-3.5 rounded-xl glass-input text-white text-sm placeholder-slate-500"
                  required
                />
                <button
                  type="submit"
                  disabled={!urlInput.trim()}
                  className="px-6 py-3.5 rounded-xl bg-gradient-to-r from-primary to-accent hover:from-primary-light hover:to-accent-light text-white font-semibold text-sm transition-all duration-300 shadow-glow-purple disabled:opacity-50 disabled:cursor-not-allowed hover:scale-[1.02] active:scale-[0.98]"
                >
                  Analyze Link
                </button>
              </div>
            </div>

            {/* Example URLs */}
            <div className="pt-2">
              <span className="text-xs text-slate-500 block mb-2 font-mono uppercase tracking-wider">Example URLs for Quick Test</span>
              <div className="flex flex-wrap gap-2">
                {examples.map((ex, idx) => (
                  <button
                    key={idx}
                    type="button"
                    onClick={() => handleExampleClick(ex.url)}
                    className="text-xs px-3 py-1.5 rounded-lg border border-white/5 bg-white/5 hover:bg-white/10 hover:border-primary-light/40 text-slate-400 hover:text-white transition-all duration-200"
                  >
                    {ex.label}
                  </button>
                ))}
              </div>
            </div>
          </form>
        ) : (
          /* Loading Scanner State */
          <div className="flex flex-col items-center justify-center py-6 space-y-6 relative z-10">
            {/* Spinning Glowing Rings */}
            <div className="relative w-20 h-20">
              <div className="absolute inset-0 rounded-full border-2 border-dashed border-primary/20 animate-spin-slow"></div>
              <div className="absolute inset-2 rounded-full border-t-2 border-b-2 border-accent animate-spin"></div>
              <div className="absolute inset-4 rounded-full bg-background flex items-center justify-center border border-white/5 shadow-inner">
                <svg className="w-6 h-6 text-accent animate-pulse" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                </svg>
              </div>
            </div>

            {/* Multi-step text notifications */}
            <div className="text-center space-y-2">
              <h4 className="text-sm font-semibold text-slate-200">Analyzing Link Architecture</h4>
              <p className="text-xs text-accent animate-pulse font-mono tracking-tight">{loadingMessages[loadingStep]}</p>
            </div>
            
            {/* Horizontal progress bar */}
            <div className="w-full max-w-xs h-1 bg-white/5 rounded-full overflow-hidden">
              <div 
                className="h-full bg-gradient-to-r from-primary to-accent transition-all duration-500"
                style={{ width: `${((loadingStep + 1) / loadingMessages.length) * 100}%` }}
              ></div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
