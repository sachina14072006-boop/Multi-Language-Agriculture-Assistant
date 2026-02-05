import axios from 'axios'

// Create axios instance with base configuration
const api = axios.create({
    baseURL: '/api',
    headers: {
        'Content-Type': 'application/json',
    },
    timeout: 60000, // 60 second timeout
})

/**
 * Send a chat message to the backend
 * @param {string} query - The user's question
 * @param {string} languageCode - Language code (en, hi, ta, ml)
 * @returns {Promise<Object>} Response with answer from AI
 */
export const sendMessage = async (query, languageCode) => {
    try {
        const response = await api.post('/chat', {
            query,
            language_code: languageCode
        })
        return response.data
    } catch (error) {
        console.error('API Error:', error)
        throw error
    }
}

/**
 * Check backend health status
 * @returns {Promise<Object>} Health status
 */
export const checkHealth = async () => {
    try {
        const response = await api.get('/health')
        return response.data
    } catch (error) {
        console.error('Health Check Error:', error)
        throw error
    }
}

export default api
