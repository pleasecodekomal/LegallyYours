// tailwind.config.js
module.exports = {
  content: ["./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        nunito: ['Nunito', 'sans-serif'],
      },
      colors: {
        primary: {
          DEFAULT: '#16a34a',   // Medium green (emerald-600)
          light: '#86efac',     // Light green
          lighter: '#bbf7d0',   // Extra light
          dark: '#166534',      // Dark green
          darker: '#14532d',    // Very dark
        },
        background: '#f0fdf4',   // Pale greenish white
        text: '#1b4332',         // Deep forest green for contrast
      },
    },
  },
  plugins: [],
}
