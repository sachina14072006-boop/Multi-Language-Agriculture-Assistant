import { useState, useEffect } from 'react'
import { Sprout, MessageCircle, Moon, Sun } from 'lucide-react'
import LanguageSelector from './components/LanguageSelector'
import ChatInterface from './components/ChatInterface'
import './App.css'

function App() {
    const [selectedLanguage, setSelectedLanguage] = useState('en')
    const [isDarkMode, setIsDarkMode] = useState(() => {
        return localStorage.getItem('theme') === 'dark'
    })
    const [messages, setMessages] = useState([
        {
            id: 1,
            type: 'bot',
            text: 'Hello! I am your AI farming assistant. Ask me anything about agriculture, crops, fertilizers, or pest control.',
            timestamp: new Date()
        }
    ])

    useEffect(() => {
        if (isDarkMode) {
            document.documentElement.classList.add('dark')
            localStorage.setItem('theme', 'dark')
        } else {
            document.documentElement.classList.remove('dark')
            localStorage.setItem('theme', 'light')
        }
    }, [isDarkMode])

    const toggleDarkMode = () => setIsDarkMode(!isDarkMode)

    return (
        <div className="min-h-screen bg-gradient-to-br from-primary-50 via-earth-50 to-primary-100 dark:from-gray-900 dark:via-gray-800 dark:to-gray-900 transition-colors duration-300">
            {/* Header */}
            <header className="bg-white dark:bg-gray-800 shadow-md border-b-4 border-primary-500 transition-colors duration-300">
                <div className="max-w-6xl mx-auto px-4 py-4 sm:px-6 lg:px-8">
                    <div className="flex items-center justify-between">
                        <div className="flex items-center space-x-3">
                            <div className="bg-primary-500 p-2 rounded-lg">
                                <Sprout className="w-8 h-8 text-white" />
                            </div>
                            <div>
                                <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Farmer AI Assistant</h1>
                                <p className="text-sm text-gray-600 dark:text-gray-400">Your Agriculture Expert</p>
                            </div>
                        </div>
                        <div className="flex items-center space-x-4">
                            <button
                                onClick={toggleDarkMode}
                                className="p-2 rounded-lg bg-gray-100 dark:bg-gray-700 text-gray-600 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-600 transition-colors"
                                aria-label="Toggle Dark Mode"
                            >
                                {isDarkMode ? <Sun className="w-5 h-5" /> : <Moon className="w-5 h-5" />}
                            </button>
                            <LanguageSelector
                                selectedLanguage={selectedLanguage}
                                onLanguageChange={setSelectedLanguage}
                            />
                        </div>
                    </div>
                </div>
            </header>

            {/* Main Content */}
            <main className="max-w-6xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
                <div className="bg-white dark:bg-gray-800 rounded-2xl shadow-xl overflow-hidden border-2 border-primary-200 dark:border-gray-700 transition-colors duration-300">
                    {/* Info Banner */}
                    <div className="bg-gradient-to-r from-primary-500 to-primary-600 px-6 py-4">
                        <div className="flex items-center space-x-2 text-white">
                            <MessageCircle className="w-5 h-5" />
                            <p className="text-sm font-medium">
                                Ask questions in {selectedLanguage === 'en' ? 'English' :
                                    selectedLanguage === 'hi' ? 'Hindi' :
                                        selectedLanguage === 'ta' ? 'Tamil' : 'Malayalam'}
                            </p>
                        </div>
                    </div>

                    {/* Chat Interface */}
                    <ChatInterface
                        messages={messages}
                        setMessages={setMessages}
                        selectedLanguage={selectedLanguage}
                        isDarkMode={isDarkMode}
                    />
                </div>

                {/* Feature Placeholders */}
                <div className="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4">
                    <div className="bg-white/60 dark:bg-gray-800/60 backdrop-blur-sm rounded-xl p-4 border-2 border-dashed border-primary-300 dark:border-gray-600">
                        <p className="text-center text-gray-500 dark:text-gray-400 text-sm">🎤 Voice Input (Coming Soon)</p>
                    </div>
                    <div className="bg-white/60 dark:bg-gray-800/60 backdrop-blur-sm rounded-xl p-4 border-2 border-dashed border-primary-300 dark:border-gray-600">
                        <p className="text-center text-gray-500 dark:text-gray-400 text-sm">📸 Image Analysis (Coming Soon)</p>
                    </div>
                    <div className="bg-white/60 dark:bg-gray-800/60 backdrop-blur-sm rounded-xl p-4 border-2 border-dashed border-primary-300 dark:border-gray-600">
                        <p className="text-center text-gray-500 dark:text-gray-400 text-sm">🌾 Crop Recommendations (Coming Soon)</p>
                    </div>
                </div>
            </main>
        </div>
    )
}

export default App
