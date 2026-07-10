import React from 'react';
import MetricGauge from './MetricGauge';
import SafeTips from './SafeTips';

export default function ResultDashboard({ result, onClear }) {
  if (!result) return null;

  const {
    url,
    normalized_url,
    verdict,
    risk_level,
    confidence_score,
    reasons,
    domain_info,
    threat_intel,
    security_recommendations
  } = result;

  // Custom styling mappings based on verdict
  const getVerdictStyles = () => {
    switch (verdict) {
      case 'Phishing':
        return {
          bg: 'bg-neon-red/10 border-neon-red/30',
          text: 'text-neon-red',
          glow: 'shadow-glow-red',
          badge: 'bg-neon-red/20 text-neon-red border-neon-red/30',
          label: 'Phishing Detected'
        };
      case 'Suspicious':
        return {
          bg: 'bg-neon-yellow/10 border-neon-yellow/30',
          text: 'text-neon-yellow',
          glow: 'shadow-glow-yellow',
          badge: 'bg-neon-yellow/20 text-neon-yellow border-neon-yellow/30',
          label: 'Suspicious Website'
        };
      default:
        return {
          bg: 'bg-neon-green/10 border-neon-green/30',
          text: 'text-neon-green',
          glow: 'shadow-glow-green',
          badge: 'bg-neon-green/20 text-neon-green border-neon-green/30',
          label: 'Legitimate / Safe'
        };
    }
  };

  const statusStyle = getVerdictStyles();

  return (
    <div className="w-full max-w-4xl mx-auto px-4 py-8 space-y-6 animate-fade-in">
      {/* URL Header */}
      <div className="flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 p-5 glass-panel rounded-xl border-white/5">
        <div className="min-w-0 flex-1">
          <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest block mb-1">Target URL</span>
          <h3 className="text-sm font-semibold text-slate-200 truncate pr-4" title={url}>
            {url}
          </h3>
          <span className="text-[10px] text-slate-400 font-mono mt-1 block truncate">
            Normalized: {normalized_url}
          </span>
        </div>
        <button
          onClick={onClear}
          className="px-4 py-2 rounded-lg bg-white/5 hover:bg-white/10 border border-white/5 hover:border-white/10 text-xs font-semibold text-slate-300 transition-all duration-200"
        >
          Scan Another URL
        </button>
      </div>

      {/* Main Analysis Grid */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        
        {/* Column 1: Verdict & Gauge */}
        <div className="glass-panel rounded-2xl p-6 border-white/5 flex flex-col items-center justify-between text-center space-y-4 md:col-span-1 shadow-glow-purple">
          <div className="space-y-2 w-full">
            <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest">Verdict Assessment</span>
            <div className={`px-4 py-2.5 rounded-xl border font-bold text-sm tracking-wider uppercase ${statusStyle.badge} ${statusStyle.glow} w-full`}>
              {statusStyle.label}
            </div>
          </div>
          
          <MetricGauge score={confidence_score} verdict={verdict} />

          <div className="text-xs text-slate-400 font-light px-2">
            The decision engine concluded a <span className="font-semibold text-white">{risk_level}</span> risk level based on heuristic, SSL, WHOIS, and ML factors.
          </div>
        </div>

        {/* Column 2 & 3: Threat Indicators & Metadata */}
        <div className="md:col-span-2 space-y-6">
          
          {/* Reasons / Flags Panel */}
          <div className="glass-panel rounded-2xl p-6 border-white/5">
            <h4 className="text-xs font-bold text-slate-500 uppercase tracking-widest mb-4">
              Analysis Findings ({reasons.length})
            </h4>
            <div className="space-y-3">
              {reasons.map((reason, idx) => (
                <div key={idx} className="flex items-start gap-3 p-3 rounded-lg bg-white/5 border border-white/5">
                  <span className="text-neon-red mt-0.5 shrink-0">
                    {verdict === 'Safe' ? (
                      <svg className="w-4 h-4 text-neon-green" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2.5" d="M5 13l4 4L19 7" />
                      </svg>
                    ) : (
                      <svg className="w-4 h-4 text-accent" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                        <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2.5" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" />
                      </svg>
                    )}
                  </span>
                  <p className="text-xs text-slate-200 leading-relaxed font-light">{reason}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Threat Intel API Widgets */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            {/* VirusTotal Widget */}
            <div className="glass-panel rounded-xl p-5 border-white/5 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest">VirusTotal Feed</span>
                <span className={`text-[10px] px-2 py-0.5 rounded font-mono font-bold ${
                  threat_intel.virustotal_detections > 0 ? 'bg-neon-red/10 text-neon-red border border-neon-red/20' : 'bg-neon-green/10 text-neon-green border border-neon-green/20'
                }`}>
                  {threat_intel.virustotal_detections > 0 ? 'FLAGGED' : 'CLEAN'}
                </span>
              </div>
              <div className="flex items-baseline gap-1">
                <span className="text-2xl font-extrabold text-white">{threat_intel.virustotal_detections}</span>
                <span className="text-xs text-slate-500">/ {threat_intel.virustotal_total || 92} vendors</span>
              </div>
              {threat_intel.virustotal_link && (
                <a
                  href={threat_intel.virustotal_link}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="text-[10px] text-primary-light hover:text-white underline block mt-2 font-semibold"
                >
                  View VirusTotal Analysis &rarr;
                </a>
              )}
            </div>

            {/* PhishTank Widget */}
            <div className="glass-panel rounded-xl p-5 border-white/5 space-y-3">
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest">PhishTank DB</span>
                <span className={`text-[10px] px-2 py-0.5 rounded font-mono font-bold ${
                  threat_intel.phishtank_flagged ? 'bg-neon-red/10 text-neon-red border border-neon-red/20' : 'bg-neon-green/10 text-neon-green border border-neon-green/20'
                }`}>
                  {threat_intel.phishtank_flagged ? 'LISTED' : 'NOT LISTED'}
                </span>
              </div>
              <div className="text-sm font-semibold text-white pt-1">
                {threat_intel.phishtank_flagged 
                  ? "Reported as verified phishing URL" 
                  : "No listings in active database"}
              </div>
              <span className="text-[10px] text-slate-500 block">Verified community threat reports.</span>
            </div>
          </div>

        </div>
      </div>

      {/* Domain Registrar & SSL Details */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-2">
        {/* Domain WHOIS Card */}
        <div className="glass-panel rounded-2xl p-6 border-white/5 space-y-4">
          <div className="flex items-center gap-2 pb-2 border-b border-white/5">
            <svg className="w-5 h-5 text-primary-light" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 11c0 3.517-1.009 6.799-2.753 9.571m-3.44-2.04l.054-.09A13.916 13.916 0 009 11.571V11a4 4 0 00-8 0v.571c0 1.925.354 3.768.999 5.467m12.114-1.272C17.93 14.77 19 11.52 19 8a5 5 0 00-10 0v1.171a3.1 3.1 0 01-.176 1.074" />
            </svg>
            <h4 className="font-bold text-sm text-slate-200">Domain Registrar Data</h4>
          </div>

          <div className="grid grid-cols-2 gap-y-3.5 gap-x-2 text-xs">
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Registrar</span>
              <span className="font-semibold text-slate-200 break-words">{domain_info.registrar}</span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Domain Age</span>
              <span className="font-semibold text-slate-200">
                {domain_info.age_days !== null ? `${domain_info.age_days} Days` : 'Unknown'}
              </span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Registration Date</span>
              <span className="font-semibold text-slate-300">{domain_info.creation_date || 'N/A'}</span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Expiration Date</span>
              <span className="font-semibold text-slate-300">{domain_info.expiry_date || 'N/A'}</span>
            </div>
          </div>
        </div>

        {/* SSL Certificate Card */}
        <div className="glass-panel rounded-2xl p-6 border-white/5 space-y-4">
          <div className="flex items-center gap-2 pb-2 border-b border-white/5">
            <svg className="w-5 h-5 text-primary-light" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
            </svg>
            <h4 className="font-bold text-sm text-slate-200">SSL Certificate Status</h4>
          </div>

          <div className="grid grid-cols-2 gap-y-3.5 gap-x-2 text-xs">
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">SSL Validity</span>
              <span className={`font-bold ${domain_info.ssl_valid ? 'text-neon-green' : 'text-neon-red'}`}>
                {domain_info.ssl_valid ? 'VALID CERTIFICATE' : 'INVALID / MISSING'}
              </span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Certificate Issuer</span>
              <span className="font-semibold text-slate-200 break-words">{domain_info.ssl_issuer}</span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Days to Expiration</span>
              <span className="font-semibold text-slate-300">
                {domain_info.ssl_days_left !== null ? `${domain_info.ssl_days_left} Days` : 'N/A'}
              </span>
            </div>
            <div>
              <span className="text-slate-500 block text-[10px] uppercase font-mono tracking-wider">Error Details</span>
              <span className="font-semibold text-slate-400 break-words">{domain_info.ssl_error || 'None'}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Security Guidance Panel */}
      <SafeTips recommendations={security_recommendations} verdict={verdict} />
    </div>
  );
}
