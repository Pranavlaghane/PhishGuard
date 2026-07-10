import React, { useEffect, useState } from 'react';

export default function MetricGauge({ score, verdict }) {
  const [offset, setOffset] = useState(283); // 2 * pi * r (r = 45)
  const radius = 45;
  const circumference = 2 * Math.PI * radius;

  useEffect(() => {
    // Calculate stroke offset
    const progressOffset = circumference - (score / 100) * circumference;
    // Animate with a brief delay
    const timer = setTimeout(() => {
      setOffset(progressOffset);
    }, 100);
    return () => clearTimeout(timer);
  }, [score, circumference]);

  // Color mapping based on verdict
  const getColorClasses = () => {
    if (verdict === 'Phishing') {
      return {
        stroke: 'stroke-neon-red',
        text: 'text-neon-red',
        glow: 'shadow-glow-red',
        trail: 'stroke-neon-red/10',
        bgGlow: 'bg-neon-red/5'
      };
    } else if (verdict === 'Suspicious') {
      return {
        stroke: 'stroke-neon-yellow',
        text: 'text-neon-yellow',
        glow: 'shadow-glow-yellow',
        trail: 'stroke-neon-yellow/10',
        bgGlow: 'bg-neon-yellow/5'
      };
    } else {
      return {
        stroke: 'stroke-neon-green',
        text: 'text-neon-green',
        glow: 'shadow-glow-green',
        trail: 'stroke-neon-green/10',
        bgGlow: 'bg-neon-green/5'
      };
    }
  };

  const colors = getColorClasses();

  return (
    <div className="flex flex-col items-center justify-center p-4">
      <div className={`relative w-36 h-36 rounded-full flex items-center justify-center border border-white/5 transition-all duration-500 ${colors.bgGlow}`}>
        {/* SVG Circle Gauge */}
        <svg className="w-full h-full -rotate-90" viewBox="0 0 100 100">
          {/* Background circle track */}
          <circle
            cx="50"
            cy="50"
            r={radius}
            className={`${colors.trail}`}
            strokeWidth="6"
            fill="transparent"
          />
          {/* Foreground progress circle */}
          <circle
            cx="50"
            cy="50"
            r={radius}
            className={`transition-all duration-1000 ease-out ${colors.stroke}`}
            strokeWidth="6"
            fill="transparent"
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            strokeLinecap="round"
          />
        </svg>

        {/* Text readout */}
        <div className="absolute inset-0 flex flex-col items-center justify-center text-center">
          <span className="text-3xl font-extrabold tracking-tight text-white leading-none">
            {Math.round(score)}
          </span>
          <span className="text-[10px] font-bold text-slate-500 uppercase tracking-widest mt-1">
            Risk Score
          </span>
        </div>
      </div>
    </div>
  );
}
