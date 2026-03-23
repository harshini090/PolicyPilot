module.exports = {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx}",
  ],
  theme: {
    extend: {
      colors: {
        'uc-red': '#E00122',
      },
    },
  },
  plugins: [require('@tailwindcss/typography')],
}
