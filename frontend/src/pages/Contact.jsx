import React, { useState } from 'react';

export default function Contact() {
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [feedbackType, setFeedbackType] = useState('bug');
  const [message, setMessage] = useState('');
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!name.trim() || !email.trim() || !message.trim()) return;
    
    // Simulate submission
    setSubmitted(true);
    // Clear inputs
    setName('');
    setEmail('');
    setMessage('');
  };

  return (
    <div className="container mx-auto px-4 py-12 max-w-4xl space-y-12 animate-fade-in min-h-[calc(100vh-8rem)]">
      
      {/* Title */}
      <div className="text-center space-y-3">
        <h2 className="text-3xl md:text-5xl font-extrabold text-white">Contact & Feedback</h2>
        <p className="text-sm md:text-base text-slate-400 font-light max-w-2xl mx-auto leading-relaxed">
          Get in touch with the development team or share your suggestions to improve our classification engine.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-5 gap-8 pt-4">
        
        {/* Left Side: Contact Information */}
        <div className="md:col-span-2 space-y-6">
          <div className="glass-panel rounded-2xl p-6 border-white/5 space-y-6 shadow-glow-purple">
            <h3 className="font-extrabold text-lg text-white">Developer Details</h3>
            
            <div className="space-y-4 text-xs">
              <div className="space-y-1">
                <span className="text-slate-500 font-mono block uppercase">Project Repository</span>
                <a href="https://github.com" target="_blank" rel="noreferrer" className="text-primary-light hover:text-white font-semibold flex items-center gap-1">
                  github.com/phishguard-ai
                </a>
              </div>

              <div className="space-y-1">
                <span className="text-slate-500 font-mono block uppercase">Email Contact</span>
                <a href="mailto:contact@phishguard.ai" className="text-primary-light hover:text-white font-semibold">
                  support@phishguard.ai
                </a>
              </div>

              <div className="space-y-1">
                <span className="text-slate-500 font-mono block uppercase">Disclaimer</span>
                <p className="text-slate-400 font-light leading-relaxed">
                  This system is provided free of charge for security awareness and research purposes. We are not responsible for sites visited outside our portal.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* Right Side: Feedback Form */}
        <div className="md:col-span-3">
          <div className="glass-panel rounded-2xl p-6 md:p-8 border-white/5 relative overflow-hidden shadow-glow-magenta">
            
            {!submitted ? (
              <form onSubmit={handleSubmit} className="space-y-5 relative z-10">
                <h3 className="font-extrabold text-lg text-white mb-2">Submit Feedback</h3>
                
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <div className="space-y-1">
                    <label className="text-xs text-slate-300 font-semibold" htmlFor="name">Name</label>
                    <input
                      id="name"
                      type="text"
                      placeholder="Your Name"
                      value={name}
                      onChange={(e) => setName(e.target.value)}
                      className="w-full px-3 py-2.5 rounded-lg glass-input text-white text-xs placeholder-slate-500"
                      required
                    />
                  </div>
                  <div className="space-y-1">
                    <label className="text-xs text-slate-300 font-semibold" htmlFor="email">Email</label>
                    <input
                      id="email"
                      type="email"
                      placeholder="name@example.com"
                      value={email}
                      onChange={(e) => setEmail(e.target.value)}
                      className="w-full px-3 py-2.5 rounded-lg glass-input text-white text-xs placeholder-slate-500"
                      required
                    />
                  </div>
                </div>

                <div className="space-y-1">
                  <label className="text-xs text-slate-300 font-semibold" htmlFor="type">Feedback Type</label>
                  <select
                    id="type"
                    value={feedbackType}
                    onChange={(e) => setFeedbackType(e.target.value)}
                    className="w-full px-3 py-2.5 rounded-lg bg-background border border-white/10 text-white text-xs"
                  >
                    <option value="bug">Report false classification / bug</option>
                    <option value="feature">Request new detection features</option>
                    <option value="other">General feedback</option>
                  </select>
                </div>

                <div className="space-y-1">
                  <label className="text-xs text-slate-300 font-semibold" htmlFor="message">Message</label>
                  <textarea
                    id="message"
                    rows="4"
                    placeholder="Provide details about the URL or suggestion..."
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                    className="w-full px-3 py-2.5 rounded-lg glass-input text-white text-xs placeholder-slate-500"
                    required
                  ></textarea>
                </div>

                <button
                  type="submit"
                  className="w-full py-3 rounded-lg bg-gradient-to-r from-primary to-accent hover:from-primary-light hover:to-accent-light text-white font-semibold text-xs transition-all duration-300 shadow-glow-magenta hover:scale-[1.01] active:scale-[0.99]"
                >
                  Send Feedback
                </button>
              </form>
            ) : (
              /* Success message state */
              <div className="flex flex-col items-center justify-center py-10 text-center space-y-4 relative z-10 animate-fade-in">
                <div className="w-14 h-14 rounded-full bg-neon-green/10 border border-neon-green/30 flex items-center justify-center text-neon-green shadow-glow-green">
                  <svg className="w-8 h-8" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2.5" d="M5 13l4 4L19 7" />
                  </svg>
                </div>
                <div className="space-y-2">
                  <h3 className="font-extrabold text-lg text-white">Feedback Received!</h3>
                  <p className="text-xs text-slate-400 max-w-sm leading-relaxed">
                    Thank you for your report. Our security researchers will review your feedback to improve our machine learning features.
                  </p>
                </div>
                <button
                  onClick={() => setSubmitted(false)}
                  className="px-5 py-2.5 rounded-lg bg-white/5 hover:bg-white/10 border border-white/5 text-xs text-slate-200 font-semibold transition-all duration-200"
                >
                  Submit Another Feedback
                </button>
              </div>
            )}
            
          </div>
        </div>

      </div>

    </div>
  );
}
