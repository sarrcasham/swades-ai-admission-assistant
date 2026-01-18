// Enhanced message rendering with animations
function addMessageToUI(message, sender, metadata = {}) {
    const messagesContainer = document.getElementById('messagesContainer');

    // Remove welcome message
    const welcomeMessage = messagesContainer.querySelector('.welcome-message');
    if (welcomeMessage && messagesContainer.children.length === 1) {
        welcomeMessage.remove();
    }

    const messageDiv = document.createElement('div');
    messageDiv.className = `message slide-up flex ${sender === 'user' ? 'justify-end' : 'justify-start'} mb-4`;

    const bubble = document.createElement('div');
    bubble.className = sender === 'user' 
        ? 'max-w-[70%] px-6 py-4 bg-gradient-to-br from-blue-600 to-blue-700 text-white rounded-2xl rounded-br-sm shadow-lg'
        : 'max-w-[70%] px-6 py-4 bg-slate-800/80 backdrop-blur-sm text-white rounded-2xl rounded-bl-sm shadow-lg border border-slate-700/50';
    
    bubble.textContent = message;
    messageDiv.appendChild(bubble);

    if (sender === 'assistant' && metadata.conversationId) {
        const indicator = document.createElement('div');
        indicator.className = 'text-xs text-slate-500 mt-1 ml-2';
        indicator.innerHTML = '🤖 <span class="text-blue-400">AI Assistant</span>';
        messageDiv.appendChild(indicator);
    }

    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}
