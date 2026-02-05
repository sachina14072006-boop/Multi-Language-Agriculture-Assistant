/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    darkMode: 'class',
    theme: {
        extend: {
            colors: {
                // Farmer-friendly green/earthy color palette
                primary: {
                    50: '#f0fdf4',
                    100: '#dcfce7',
                    200: '#bbf7d0',
                    300: '#86efac',
                    400: '#4ade80',
                    500: '#22c55e',
                    600: '#16a34a',
                    700: '#15803d',
                    800: '#166534',
                    900: '#14532d',
                },
                earth: {
                    50: '#faf8f3',
                    100: '#f5f1e6',
                    200: '#e8dfc7',
                    300: '#d4c5a0',
                    400: '#b8a478',
                    500: '#9d8659',
                    600: '#7d6a47',
                    700: '#5f523a',
                    800: '#4a4030',
                    900: '#3d3528',
                }
            },
            fontFamily: {
                sans: ['Inter', 'system-ui', 'sans-serif'],
            }
        },
    },
    plugins: [],
}
