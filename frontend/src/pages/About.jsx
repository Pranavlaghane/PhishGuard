import React from 'react';

export default function About() {
  const featuresList = [
    { title: 'Structural Features', desc: 'Analyzes URL length, domain length, number of dots, hyphens, subdomains, special characters, and digits-to-letters ratio.' },
    { title: 'Security Protocols', desc: 'Verifies SSL/TLS certificates dynamically, detects HTTPS enforcement, port definitions, and unencrypted HTTP channels.' },
    { title: 'Semantic Keywords', desc: 'Searches for highly targeted phishing indicators like "login", "banking", "verify", "secure", "credentials", "billing".' },
    { title: 'Brand Typo-squatting', desc: 'Calculates string Edit distances (Levenshtein) to detect popular brand spoofing (e.g. paypa1, micros0ft, netf1ix).' },
    { title: 'Domain Complexity', desc: 'Computes Shannon Entropy of the domain name string to flags randomly generated subdomains used in Domain Generation Algorithms (DGA).' },
    { title: 'Threat Intelligence', desc: 'Runs real-time verification against VirusTotal scan databases and PhishTank community-reported URLs.' }
  ];

  return (
    <div className="container mx-auto px-4 py-12 max-w-4xl space-y-12 animate-fade-in min-h-[calc(100vh-8rem)]">
      
      {/* Title */}
      <div className="text-center space-y-3">
        <h2 className="text-3xl md:text-5xl font-extrabold text-white">How Detection Works</h2>
        <p className="text-sm md:text-base text-slate-400 font-light max-w-2xl mx-auto leading-relaxed">
          PhishGuard AI combines traditional threat database intelligence with a local machine learning prediction model.
        </p>
      </div>

      {/* Grid of details */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-4">
        <div className="glass-panel rounded-2xl p-6 border-white/5 space-y-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-primary/10 border border-primary/20 flex items-center justify-center text-primary-light font-bold">
              ML
            </div>
            <h3 className="font-extrabold text-lg text-white">Random Forest Engine</h3>
          </div>
          <p className="text-xs text-slate-300 leading-relaxed font-light">
            Our machine learning engine uses a <strong>Random Forest Classifier</strong> trained on 10,000 synthesized samples matching standard and malicious URL behaviors. By generating hundreds of decision trees during classification, the model evaluates non-linear correlations between URL attributes with high generalizability and resilience to noise.
          </p>
        </div>

        <div className="glass-panel rounded-2xl p-6 border-white/5 space-y-4">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 rounded-xl bg-accent/10 border border-accent/20 flex items-center justify-center text-accent-light font-bold">
              DI
            </div>
            <h3 className="font-extrabold text-lg text-white">Dynamic Inspectors</h3>
          </div>
          <p className="text-xs text-slate-300 leading-relaxed font-light">
            Behind the scenes, the server initiates raw socket queries on port 43 (WHOIS) and port 443 (SSL/TLS) to confirm domain age and cryptographic validity. Phishing websites frequently use short-lived domains (less than 30 days old) and invalid certificates to trick users.
          </p>
        </div>
      </div>

      {/* Feature list */}
      <div className="space-y-6">
        <h3 className="text-xl font-bold text-slate-200 border-b border-white/5 pb-2">Analysis Dimensions</h3>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
          {featuresList.map((item, idx) => (
            <div key={idx} className="glass-panel rounded-xl p-5 border-white/5 space-y-2">
              <span className="text-[10px] text-slate-500 font-mono font-bold tracking-wider">DIMENSION 0{idx + 1}</span>
              <h4 className="font-extrabold text-sm text-slate-200">{item.title}</h4>
              <p className="text-xs text-slate-400 font-light leading-relaxed">{item.desc}</p>
            </div>
          ))}
        </div>
      </div>

      {/* FAQ */}
      <div className="space-y-6 pt-4">
        <h3 className="text-xl font-bold text-slate-200 border-b border-white/5 pb-2">Frequently Asked Questions</h3>
        <div className="space-y-4">
          <div className="p-5 glass-panel rounded-xl border-white/5 space-y-2">
            <h4 className="font-bold text-sm text-white">Is this website 100% accurate?</h4>
            <p className="text-xs text-slate-400 font-light leading-relaxed">
              No machine learning model is 100% accurate. PhishGuard AI is designed as a heuristic assistance tool. We combine multiple security layers (threat intelligence feeds + SSL/WHOIS + ML structural classification) to maximize detection but always recommend standard browser protection policies.
            </p>
          </div>
          <div className="p-5 glass-panel rounded-xl border-white/5 space-y-2">
            <h4 className="font-bold text-sm text-white">Do you log my search history?</h4>
            <p className="text-xs text-slate-400 font-light leading-relaxed">
              We respect your privacy. All scans are processed in-memory. The application has no connected persistent database, meaning no user information or scan records are saved or cataloged.
            </p>
          </div>
        </div>
      </div>

    </div>
  );
}
