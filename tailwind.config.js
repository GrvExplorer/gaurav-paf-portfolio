/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        canvas: '#F7F4EE',
        surface: '#FDFBF7',
        hairline: '#E5DFD3',
        ink: '#151413',
        stoneMuted: '#57534E',
        vermilion: '#B84314',
        vermilionHover: '#9A3610',
        cinema: '#11100F',
      },
      fontFamily: {
        serif: ['"Instrument Serif"', '"Noto Sans Devanagari"', 'Georgia', 'serif'],
        sans: ['"Plus Jakarta Sans"', '"Noto Sans Devanagari"', 'system-ui', 'sans-serif'],
        mono: ['"JetBrains Mono"', 'ui-monospace', 'SFMono-Regular', 'monospace'],
      },
    },
  },
  plugins: [],
};
