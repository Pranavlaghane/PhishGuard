import React from 'react';

export default function SafeTips({ recommendations, verdict }) {
  const getHeaderStyle = () => {
    if (verdict === 'Phishing') {
      return {
        bg: 'bg-neon-red/10',
        text: 'text-neon-red',
        border: 'border-neon-red/20',
        iconColor: 'text-neon-red',
        title: 'Actionable Threat Countermeasures'
      };
    } else if (verdict === 'Suspicious') {
      return {
        bg: 'bg-neon-yellow/10',
        text: 'text-neon-yellow',
        border: 'border-neon-yellow/20',
        iconColor: 'text-neon-yellow',
        title: 'Precautionary Security Directives'
      };
    } else {
      return {
        bg: 'bg-neon-green/10',
        text: 'text-neon-green',
        border: 'border-neon-green/20',
        iconColor: 'text-neon-green',
        title: 'Safe Operations Directives'
      };
    }
  };

  const style = getHeaderStyle();

  return (
    <div className={`rounded-xl border p-5 ${style.bg} ${style.border}`}>
      <div className="flex items-center gap-2 mb-4">
        <svg className={`w-5 h-5 ${style.iconColor}`} fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
        </svg>
        <h4 className={`font-bold text-sm uppercase tracking-wider ${style.text}`}>
          {style.title}
        </h4>
      </div>

      <ul className="space-y-3">
        {recommendations.map((rec, index) => (
          <li key={index} className="flex items-start gap-2.5 text-xs text-slate-300 leading-relaxed">
            <span className={`inline-flex items-center justify-center w-5 h-5 rounded-full bg-white/5 border border-white/10 shrink-0 text-[10px] font-bold ${style.text}`}>
              {index + 1}
            </span>
            <span>{rec}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
