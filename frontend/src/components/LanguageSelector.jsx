import { Globe } from 'lucide-react'

const LANGUAGES = [
    { code: 'en', name: 'English', flag: '🇬🇧' },
    { code: 'hi', name: 'हिंदी (Hindi)', flag: '🇮🇳' },
    { code: 'ta', name: 'தமிழ் (Tamil)', flag: '🇮🇳' },
    { code: 'ml', name: 'മലയാളം (Malayalam)', flag: '🇮🇳' }
]

function LanguageSelector({ selectedLanguage, onLanguageChange }) {
    const currentLang = LANGUAGES.find(lang => lang.code === selectedLanguage)

    return (
        <div className="relative inline-block transition-colors duration-300">
            <label htmlFor="language-select" className="sr-only">Select Language</label>
            <div className="flex items-center space-x-2 bg-primary-50 dark:bg-gray-700 border-2 border-primary-300 dark:border-gray-600 rounded-lg px-4 py-2 hover:bg-primary-100 dark:hover:bg-gray-600 transition-colors">
                <Globe className="w-5 h-5 text-primary-600 dark:text-primary-400" />
                <select
                    id="language-select"
                    value={selectedLanguage}
                    onChange={(e) => onLanguageChange(e.target.value)}
                    className="bg-transparent text-gray-800 dark:text-white font-medium text-sm focus:outline-none cursor-pointer pr-2"
                >
                    {LANGUAGES.map(lang => (
                        <option key={lang.code} value={lang.code} className="bg-white dark:bg-gray-800">
                            {lang.flag} {lang.name}
                        </option>
                    ))}
                </select>
            </div>
        </div>
    )
}

export default LanguageSelector
