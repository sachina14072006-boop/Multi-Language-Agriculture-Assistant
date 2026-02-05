import { useState, useRef, useEffect } from 'react'
import { Send, Loader2, Bot, User } from 'lucide-react'
import { sendMessage } from '../services/api'

function ChatInterface({ messages, setMessages, selectedLanguage }) {
    const [inputText, setInputText] = useState('')
    const [isLoading, setIsLoading] = useState(false)
    const messagesEndRef = useRef(null)
    const inputRef = useRef(null)

    // Auto-scroll to bottom when new messages arrive
    const scrollToBottom = () => {
        messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
    }

    useEffect(() => {
        scrollToBottom()
    }, [messages])

    const handleSendMessage = async (e) => {
        e.preventDefault()

        if (!inputText.trim() || isLoading) return

        const userMessage = {
            id: Date.now(),
            type: 'user',
            text: inputText,
            timestamp: new Date()
        }

        // Add user message to chat
        setMessages(prev => [...prev, userMessage])
        setInputText('')
        setIsLoading(true)

        try {
            // Call backend API
            const response = await sendMessage(inputText, selectedLanguage)

            const botMessage = {
                id: Date.now() + 1,
                type: 'bot',
                text: response.answer,
                timestamp: new Date()
            }

            setMessages(prev => [...prev, botMessage])
        } catch (error) {
            console.error('Error sending message:', error)

            const errorMessage = {
                id: Date.now() + 1,
                type: 'bot',
                text: 'Sorry, I encountered an error. Please make sure the backend server is running and try again.',
                timestamp: new Date(),
                isError: true
            }

            setMessages(prev => [...prev, errorMessage])
        } finally {
            setIsLoading(false)
            inputRef.current?.focus()
        }
    }

    return (
        <div className="flex flex-col h-full bg-white dark:bg-gray-800 transition-colors duration-300">
            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto p-6 space-y-4 chat-container">
                {messages.map((message) => (
                    <MessageBubble key={message.id} message={message} />
                ))}

                {isLoading && (
                    <div className="flex items-center space-x-2 text-primary-600 dark:text-primary-400">
                        <Loader2 className="w-5 h-5 animate-spin" />
                        <span className="text-sm">AI is thinking...</span>
                    </div>
                )}

                <div ref={messagesEndRef} />
            </div>

            {/* Input Area */}
            <div className="border-t-2 border-gray-100 dark:border-gray-700 bg-gray-50 dark:bg-gray-900 p-4 transition-colors duration-300">
                <form onSubmit={handleSendMessage} className="flex space-x-3">
                    <input
                        ref={inputRef}
                        type="text"
                        value={inputText}
                        onChange={(e) => setInputText(e.target.value)}
                        placeholder="Ask about crops, fertilizers, pests, diseases..."
                        className="flex-1 px-4 py-3 border-2 border-primary-300 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-900 dark:text-white rounded-xl focus:outline-none focus:ring-2 focus:ring-primary-500 focus:border-transparent text-base transition-colors duration-300 placeholder-gray-400 dark:placeholder-gray-500"
                        disabled={isLoading}
                    />
                    <button
                        type="submit"
                        disabled={!inputText.trim() || isLoading}
                        className="bg-primary-500 hover:bg-primary-600 disabled:bg-gray-300 dark:disabled:bg-gray-700 disabled:cursor-not-allowed text-white px-6 py-3 rounded-xl font-medium flex items-center space-x-2 transition-colors shadow-lg hover:shadow-xl"
                    >
                        <Send className="w-5 h-5" />
                        <span className="hidden sm:inline">Send</span>
                    </button>
                </form>
            </div>
        </div>
    )
}

// Message Bubble Component
function MessageBubble({ message }) {
    const isBot = message.type === 'bot'
    const isError = message.isError

    return (
        <div className={`flex ${isBot ? 'justify-start' : 'justify-end'}`}>
            <div className={`flex items-start space-x-2 max-w-[80%] ${isBot ? 'flex-row' : 'flex-row-reverse space-x-reverse'}`}>
                {/* Avatar */}
                <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center shadow-sm ${isBot ? 'bg-primary-500' : 'bg-earth-500'
                    }`}>
                    {isBot ? (
                        <Bot className="w-5 h-5 text-white" />
                    ) : (
                        <User className="w-5 h-5 text-white" />
                    )}
                </div>

                {/* Message Content */}
                <div className={`rounded-2xl px-4 py-3 shadow-sm transition-colors duration-300 ${isBot
                    ? isError
                        ? 'bg-red-100 dark:bg-red-900/30 border-2 border-red-300 dark:border-red-800'
                        : 'bg-primary-100 dark:bg-primary-900/30 border-2 border-primary-300 dark:border-primary-800'
                    : 'bg-earth-500 dark:bg-earth-600 text-white'
                    }`}>
                    <p className={`text-sm sm:text-base ${isBot && !isError ? 'text-gray-800 dark:text-gray-100' : isError ? 'text-red-800 dark:text-red-200' : 'text-white'}`}>
                        {message.text}
                    </p>
                    <p className={`text-xs mt-1 ${isBot && !isError ? 'text-gray-500 dark:text-gray-400' : isError ? 'text-red-600 dark:text-red-400' : 'text-white/80'}`}>
                        {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </p>
                </div>
            </div>
        </div>
    )
}

export default ChatInterface
