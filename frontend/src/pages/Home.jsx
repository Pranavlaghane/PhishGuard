import React, { useState } from 'react';
import Hero from '../components/Hero';
import ScanForm from '../components/ScanForm';
import ResultDashboard from '../components/ResultDashboard';

export default function Home() {
  const [scanResult, setScanResult] = useState(null);
  const [error, setError] = useState(null);
  const [isScanning, setIsScanning] = useState(false);

  const handleScanStart = () => {
    setIsScanning(true);
    setScanResult(null);
    setError(null);
  };

  const handleScanSuccess = (data) => {
    setScanResult(data);
    setIsScanning(false);
  };

  const handleScanError = (errMsg) => {
    setError(errMsg || 'An error occurred during scanning. Make sure the backend server is running.');
    setIsScanning(false);
  };

  const handleClear = () => {
    setScanResult(null);
    setError(null);
  };

  return (
    <div className="container mx-auto px-4 py-8 space-y-8 min-h-[calc(100vh-8rem)]">
      {!scanResult && <Hero />}
      
      {!scanResult && (
        <ScanForm
          onScanStart={handleScanStart}
          onScanSuccess={handleScanSuccess}
          onScanError={handleScanError}
        />
      )}

      {/* Error Alert */}
      {error && (
        <div className="w-full max-w-xl mx-auto px-4 animate-fade-in">
          <div className="p-4 rounded-xl border border-neon-red/20 bg-neon-red/10 flex items-start gap-3">
            <svg className="w-5 h-5 text-neon-red shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
            </svg>
            <div className="space-y-1">
              <h4 className="text-sm font-semibold text-white">Analysis Interrupted</h4>
              <p className="text-xs text-slate-300 leading-relaxed">{error}</p>
              <button 
                onClick={handleClear}
                className="text-xs text-primary-light hover:text-white underline font-semibold mt-1 block"
              >
                Reset Scanner
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Result Display */}
      {scanResult && (
        <ResultDashboard result={scanResult} onClear={handleClear} />
      )}
    </div>
  );
}
