import type { Config } from 'tailwindcss';

const config: Config = {
  content: [
    './src/**/*.{js,ts,jsx,tsx}',
    './app/**/*.{js,ts,jsx,tsx}'
  ],
  theme: {
    extend: {
      colors: {
        surface: '#0A0A0A',
        panel: '#111111',
        accent: '#4F8CFF',
        muted: '#8B99B8'
      },
      boxShadow: {
        glow: '0 0 30px rgba(79, 140, 255, 0.14)'
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        display: ['Space Grotesk', 'Inter', 'sans-serif']
      }
    }
  },
  plugins: [require('@tailwindcss/typography')]
};

export default config;
