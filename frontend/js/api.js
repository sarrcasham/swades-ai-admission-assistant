// API Configuration
const API_BASE_URL = 'http://127.0.0.1:8000';

class APIClient {
    async sendMessage(message, studentId, language) {
        try {
            console.log('Sending message:', { message, studentId, language });
            const response = await fetch(`${API_BASE_URL}/chat/messages`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Accept': 'application/json'
                },
                body: JSON.stringify({
                    message: message,
                    student_id: studentId,
                    language: language
                })
            });

            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }

            const data = await response.json();
            console.log('API Response:', data);
            return data;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    }

    async getAgentCapabilities() {
        try {
            const response = await fetch(`${API_BASE_URL}/agents/capabilities`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json'
                }
            });

            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Error fetching agent capabilities:', error);
            return [];
        }
    }

    async getAgentStatus() {
        try {
            const response = await fetch(`${API_BASE_URL}/agents/status`, {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json'
                }
            });

            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error('Error fetching agent status:', error);
            return null;
        }
    }
}

// Create global API client
const apiClient = new APIClient();
