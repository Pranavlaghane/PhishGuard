import React from 'react';

export default function Hero() {
  return (
    <div className="relative text-center max-w-3xl mx-auto pt-10 pb-8 px-4">
      {/* Accent Subtitle */}
      <div className="inline-flex items-center gap-2 mb-4">
        <span className="h-px w-8 bg-accent"></span>
        <span className="text-xs uppercase tracking-widest text-accent font-bold font-mono">
          Security Re-imagined
        </span>
        <span className="h-px w-8 bg-accent"></span>
      </div>

      {/* Main Title */}
      <h1 className="text-4xl md:text-6xl font-extrabold tracking-tight text-white mb-6 leading-tight">
        Web-Based Phishing <br />
        <span className="bg-gradient-to-r from-primary-light via-accent to-accent bg-clip-text text-transparent">
          URL Detection Core
        </span>
      </h1>

      {/* Subtitle */}
      <p className="text-base md:text-lg text-slate-400 font-light max-w-2xl mx-auto leading-relaxed">
        PhishGuard AI analyzes domain age, certificate details, threat feeds, and structural features in real-time. Enter any link below to obtain a visual security analysis and threat verdict instantly.
      </p>
    </div>
  );
}
