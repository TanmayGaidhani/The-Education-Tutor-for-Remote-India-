// Chat functionality with enhanced features
let isProcessing = false;
let messageCount = 0;

function askQuestion() {
    if (isProcessing) return;
    
    const questionInput = document.getElementById('questionInput');
    const question = questionInput.value.trim();
    
    if (!question) {
        showNotification('Please enter a question', 'warning');
        return;
    }
    
    const subject = document.getElementById('subject').value;
    const language = document.getElementById('language').value;
    
    // Add user message to chat
    addMessage(question, 'user');
    questionInput.value = '';
    messageCount++;
    
    // Show loading with typing indicator
    const loadingId = addMessage('AI is thinking...', 'bot', true);
    isProcessing = true;
    
    // Send to backend
    fetch('/chat/ask', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({
            question: question,
            subject: subject,
            language: language
        })
    })
    .then(response => response.json())
    .then(data => {
        // Remove loading message
        removeMessage(loadingId);
        
        if (data.success) {
            let reply = data.reply;
            
            // Show translation if available
            if (data.translation && data.translation.note) {
                reply += `\n\n📝 ${data.translation.note}`;
            }
            
            addMessage(reply, 'bot');
            
            // Show helpful tips after first question
            if (messageCount === 1) {
                setTimeout(() => {
                    addMessage('💡 Tip: You can ask follow-up questions! I remember our conversation.', 'bot', false, 'tip');
                }, 1000);
            }
        } else {
            addMessage('❌ ' + data.reply, 'bot', false, 'error');
        }
        
        isProcessing = false;
    })
    .catch(error => {
        removeMessage(loadingId);
        addMessage('❌ Error connecting to server. Please check your internet connection and try again.', 'bot', false, 'error');
        isProcessing = false;
        console.error('Error:', error);
    });
}

function addMessage(text, type, isLoading = false, extraClass = '') {
    const messagesContainer = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    const messageId = 'msg-' + Date.now() + '-' + Math.random();
    
    messageDiv.id = messageId;
    messageDiv.className = `message ${type}-message ${extraClass}`;
    
    if (isLoading) {
        messageDiv.innerHTML = `
            <div class="typing-indicator">
                <span></span>
                <span></span>
                <span></span>
            </div>
            <p>${text}</p>
        `;
    } else {
        // Format text with line breaks and basic markdown
        let formattedText = text
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>');
        
        messageDiv.innerHTML = `<p>${formattedText}</p>`;
    }
    
    messagesContainer.appendChild(messageDiv);
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
    
    return messageId;
}

function removeMessage(messageId) {
    const message = document.getElementById(messageId);
    if (message) {
        message.remove();
    }
}

function handleKeyPress(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        askQuestion();
    }
}

function viewHistory() {
    fetch('/chat/history')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                const questions = data.questions;
                
                if (questions.length === 0) {
                    showNotification('No question history yet. Start asking questions!', 'info');
                    return;
                }
                
                // Clear chat and show history
                const messagesContainer = document.getElementById('chatMessages');
                messagesContainer.innerHTML = '<div class="message bot-message"><p>📚 Your Question History (Last 50)</p></div>';
                
                questions.forEach(q => {
                    addMessage(`[${q.subject}] ${q.question}`, 'user');
                    addMessage(q.answer, 'bot');
                });
                
                // Add button to clear history view
                const clearBtn = document.createElement('div');
                clearBtn.className = 'message bot-message tip';
                clearBtn.innerHTML = '<p>💡 <a href="#" onclick="location.reload()">Click here</a> to start a new conversation</p>';
                messagesContainer.appendChild(clearBtn);
            }
        })
        .catch(error => {
            showNotification('Error loading history', 'error');
            console.error('Error:', error);
        });
}

function startVoiceInput() {
    // Check if browser supports speech recognition
    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
        showNotification('Voice input is not supported in your browser. Please use Chrome or Edge.', 'warning');
        return;
    }
    
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    const recognition = new SpeechRecognition();
    
    recognition.lang = 'en-IN'; // Indian English
    recognition.interimResults = false;
    recognition.maxAlternatives = 1;
    
    const questionInput = document.getElementById('questionInput');
    
    recognition.onstart = function() {
        questionInput.placeholder = '🎤 Listening... Speak now!';
        questionInput.style.borderColor = '#667eea';
        showNotification('Listening... Speak your question', 'info');
    };
    
    recognition.onresult = function(event) {
        const transcript = event.results[0][0].transcript;
        questionInput.value = transcript;
        questionInput.placeholder = 'Type your question here...';
        questionInput.style.borderColor = '#ddd';
        showNotification('Got it! Click Send or press Enter', 'success');
    };
    
    recognition.onerror = function(event) {
        showNotification('Voice recognition error: ' + event.error, 'error');
        questionInput.placeholder = 'Type your question here...';
        questionInput.style.borderColor = '#ddd';
    };
    
    recognition.onend = function() {
        questionInput.placeholder = 'Type your question here...';
        questionInput.style.borderColor = '#ddd';
    };
    
    recognition.start();
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 80px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'error' ? '#f8d7da' : type === 'success' ? '#d4edda' : type === 'warning' ? '#fff3cd' : '#d1ecf1'};
        color: ${type === 'error' ? '#721c24' : type === 'success' ? '#155724' : type === 'warning' ? '#856404' : '#0c5460'};
        border-radius: 5px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        z-index: 1000;
        animation: slideIn 0.3s ease-out;
    `;
    
    document.body.appendChild(notification);
    
    // Remove after 3 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Add CSS for typing indicator
const style = document.createElement('style');
style.textContent = `
    .typing-indicator {
        display: inline-flex;
        gap: 4px;
        margin-right: 10px;
    }
    
    .typing-indicator span {
        width: 8px;
        height: 8px;
        background: #667eea;
        border-radius: 50%;
        animation: typing 1.4s infinite;
    }
    
    .typing-indicator span:nth-child(2) {
        animation-delay: 0.2s;
    }
    
    .typing-indicator span:nth-child(3) {
        animation-delay: 0.4s;
    }
    
    @keyframes typing {
        0%, 60%, 100% { transform: translateY(0); }
        30% { transform: translateY(-10px); }
    }
    
    @keyframes slideIn {
        from { transform: translateX(400px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(400px); opacity: 0; }
    }
    
    .message.tip {
        background: #fff3cd !important;
        border-left: 4px solid #ffc107;
    }
    
    .message.error {
        background: #f8d7da !important;
        border-left: 4px solid #dc3545;
    }
`;
document.head.appendChild(style);

// Auto-focus on input when page loads
window.onload = function() {
    document.getElementById('questionInput').focus();
    
    // Show welcome message with examples
    setTimeout(() => {
        addMessage(`👋 Welcome! I'm your AI tutor. I can help you with any subject. Here are some example questions:

• What is photosynthesis?
• Explain Newton's laws in simple language
• How do I solve 2x + 5 = 15?
• What is Python programming?

Ask me anything!`, 'bot', false, 'tip');
    }, 500);
};
