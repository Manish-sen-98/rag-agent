document.addEventListener('DOMContentLoaded', () => {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatMessages = document.getElementById('chat-messages');
    const clearChatBtn = document.getElementById('clear-chat');

    /**
     * Appends a message to the chat container
     * @param {string} text - The message text
     * @param {boolean} isUser - Whether the message is from the user
     */
    function appendMessage(text, isUser = false) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user' : 'assistant'}`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.innerHTML = isUser ? '<i class="fa-solid fa-user"></i>' : '<i class="fa-solid fa-robot"></i>';

        const content = document.createElement('div');
        content.className = 'message-content';
        content.innerHTML = `<p>${text}</p>`;

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);
        chatMessages.appendChild(messageDiv);

        // Scroll to bottom
        chatMessages.scrollTop = chatMessages.scrollHeight;
        
        return messageDiv;
    }

    /**
     * Shows a typing indicator for the assistant
     */
    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.className = 'message assistant typing-indicator';
        typingDiv.innerHTML = `
            <div class="message-avatar"><i class="fa-solid fa-robot"></i></div>
            <div class="message-content">
                <div class="typing">
                    <span></span><span></span><span></span>
                </div>
            </div>
        `;
        chatMessages.appendChild(typingDiv);
        chatMessages.scrollTop = chatMessages.scrollHeight;
        return typingDiv;
    }

    /**
     * Handles the form submission
     */
    async function handleSubmit(e) {
        e.preventDefault();
        const message = userInput.value.trim();
        
        if (!message) return;

        // Clear input
        userInput.value = '';

        // Add user message to UI
        appendMessage(message, true);

        // Show typing indicator
        const typingIndicator = showTypingIndicator();

        try {
            // Send request to FastAPI backend
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ message: message })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();
            
            // Remove typing indicator
            typingIndicator.remove();

            // Add assistant response to UI
            appendMessage(data.response);

        } catch (error) {
            console.error('Error:', error);
            typingIndicator.remove();
            appendMessage('Sorry, I encountered an error. Please make sure the backend is running and you have ingested your data.');
        }
    }

    chatForm.addEventListener('submit', handleSubmit);

    // Clear chat functionality
    clearChatBtn.addEventListener('click', () => {
        if (confirm('Are you sure you want to clear the conversation?')) {
            // Remove all messages except the first welcome message
            const messages = chatMessages.querySelectorAll('.message');
            for (let i = 1; i < messages.length; i++) {
                messages[i].remove();
            }
        }
    });

    // Auto-focus input on load
    userInput.focus();
});
