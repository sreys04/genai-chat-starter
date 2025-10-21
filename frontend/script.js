// API Configuration
const API_BASE_URL = window.location.origin;

// DOM Elements
const chatHistory = document.getElementById('chatHistory');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const temperatureSlider = document.getElementById('temperatureSlider');
const tempValue = document.getElementById('tempValue');
const status = document.getElementById('status');

// State
let isLoading = false;

// Initialize the app
document.addEventListener('DOMContentLoaded', function() {
    // Add enter key support
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    // Add welcome message
    addMessage('assistant', 'Welcome to GenAI Fullstack Starter! I\'m a demo assistant. Ask me anything to test the chat functionality.', {
        model: 'demo',
        timestamp: new Date().toLocaleTimeString()
    });

    // Check API health on load
    checkHealth();
});

function updateTemperature(value) {
    tempValue.textContent = value;
}

function setStatus(message, type = '') {
    status.textContent = message;
    status.className = `status ${type}`;
}

function addMessage(role, content, metadata = {}) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(contentDiv);
    
    // Add metadata if provided
    if (Object.keys(metadata).length > 0) {
        const metadataDiv = document.createElement('div');
        metadataDiv.className = 'message-metadata';
        
        const metadataText = [];
        if (metadata.model) metadataText.push(`Model: ${metadata.model}`);
        if (metadata.temperature) metadataText.push(`Temp: ${metadata.temperature}`);
        if (metadata.tokens_used) metadataText.push(`Tokens: ${metadata.tokens_used}`);
        if (metadata.timestamp) metadataText.push(`Time: ${metadata.timestamp}`);
        
        metadataDiv.textContent = metadataText.join(' • ');
        messageDiv.appendChild(metadataDiv);
    }
    
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

function setLoading(loading) {
    isLoading = loading;
    sendButton.disabled = loading;
    sendButton.textContent = loading ? 'Sending...' : 'Send';
    
    if (loading) {
        setStatus('Sending message', 'loading');
    } else {
        setStatus('Ready', '');
    }
}

async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message || isLoading) return;
    
    // Clear input and show user message
    messageInput.value = '';
    addMessage('user', message, { timestamp: new Date().toLocaleTimeString() });
    
    setLoading(true);
    
    try {
        const response = await fetch(`${API_BASE_URL}/api/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                temperature: parseFloat(temperatureSlider.value)
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Add assistant response
        addMessage('assistant', data.response, {
            ...data.metadata,
            timestamp: new Date().toLocaleTimeString()
        });
        
        setStatus('Message sent successfully', 'healthy');
        
    } catch (error) {
        console.error('Error sending message:', error);
        addMessage('assistant', `Error: ${error.message}. Please check if the backend server is running.`, {
            error: true,
            timestamp: new Date().toLocaleTimeString()
        });
        setStatus('Error sending message', 'error');
    } finally {
        setLoading(false);
        messageInput.focus();
    }
}

async function checkHealth() {
    try {
        setStatus('Checking API health', 'loading');
        
        const response = await fetch(`${API_BASE_URL}/api/health`);
        const data = await response.json();
        
        if (response.ok && data.status === 'healthy') {
            setStatus('API is healthy', 'healthy');
        } else {
            setStatus('API health check failed', 'error');
        }
        
    } catch (error) {
        console.error('Health check failed:', error);
        setStatus('API is not responding. Make sure the backend server is running.', 'error');
    }
}

// Utility function to format JSON nicely
function formatJSON(obj) {
    return JSON.stringify(obj, null, 2);
}

// Add some keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + Enter to send message
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        sendMessage();
    }
    
    // Ctrl/Cmd + K to clear chat
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        clearChat();
    }
});

function clearChat() {
    chatHistory.innerHTML = '';
    addMessage('assistant', 'Chat cleared. How can I help you?', {
        model: 'demo',
        timestamp: new Date().toLocaleTimeString()
    });
}