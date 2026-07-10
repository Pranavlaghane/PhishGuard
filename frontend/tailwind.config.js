/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: {
          DEFAULT: '#04020a',
          card: 'rgba(15, 10, 25, 0.45)',
          input: 'rgba(20, 15, 35, 0.6)',
        },
        primary: {
          DEFAULT: '#8b5cf6', // Violet
          light: '#c084fc',
          dark: '#5b21b6',
        },
        accent: {
          DEFAULT: '#d946ef', // Magenta
          light: '#f472b6',
          dark: '#a21caf',
        },
        neon: {
          green: '#10b981',
          yellow: '#f59e0b',
          red: '#f43f5e',
        }
      },
      backdropBlur: {
        xs: '2px',
      },
      boxShadow: {
        'glow-purple': '0 0 15px rgba(139, 92, 246, 0.3)',
        'glow-magenta': '0 0 15px rgba(217, 70, 239, 0.3)',
        'glow-red': '0 0 15px rgba(244, 63, 94, 0.4)',
        'glow-green': '0 0 15px rgba(16, 185, 129, 0.4)',
        'glow-yellow': '0 0 15px rgba(245, 158, 11, 0.4)',
      }
    },
  },
  plugins: [],
}
