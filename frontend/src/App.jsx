import React, { useState } from 'react';
import Navigation from './components/Navigation';
import Home from './pages/Home';
import About from './pages/About';
import Contact from './pages/Contact';

export default function App() {
  const [activeTab, setActiveTab] = useState('scan');

  const renderContent = () => {
    switch (activeTab) {
      case 'about':
        return <About />;
      case 'contact':
        return <Contact />;
      default:
        return <Home />;
    }
  };

  return (
    <div className="relative min-h-screen flex flex-col overflow-hidden">
      {/* Dynamic Background Image Layer with opacity gradient overlay */}
      <div className="bg-liquid-effect"></div>
      
      {/* Sticky Navigation */}
      <Navigation activeTab={activeTab} setActiveTab={setActiveTab} />

      {/* Main Page Area */}
      <main className="flex-1 relative z-10">
        {renderContent()}
      </main>

      {/* Footer */}
      <footer className="relative z-10 w-full py-6 border-t border-white/5 bg-background/80 backdrop-blur-sm">
        <div className="container mx-auto px-4 flex flex-col md:flex-row items-center justify-between gap-4 text-xs text-slate-500">
          <p>&copy; {new Date().getFullYear()} PhishGuard AI. All rights reserved.</p>
          <div className="flex gap-4">
            <a href="#scan" onClick={() => setActiveTab('scan')} className="hover:text-slate-300">Scanner</a>
            <a href="#about" onClick={() => setActiveTab('about')} className="hover:text-slate-300">Technical Details</a>
            <a href="#contact" onClick={() => setActiveTab('contact')} className="hover:text-slate-300">Contact & Support</a>
          </div>
        </div>
      </footer>
    </div>
  );
}
