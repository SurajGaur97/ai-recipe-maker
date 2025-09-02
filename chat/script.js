const chatHistoryElement = document.getElementById('chat-history');
const userInputElement = document.getElementById('user-input');
const sendButton = document.getElementById('send-button');

//chathistory will have all the contextual data that is required for LLM to generate response 
let chat_history = [];

//chat_history.push({ message: chatHistoryElement.innerHTML, role: 'user' }); 
sendButton.addEventListener('click', async () => {
    const message = userInputElement.value.trim();
    if (!message) {
        return;
    }

    //Append user message to chat history
    //Get the 'recipeData' from sessionStorage and append it to the chat history
    const recipeData = sessionStorage.getItem('recipeData');
    chat_history.push({ message: recipeData, role: 'ChatBot' });
    chat_history.push({ message: message, role: 'User' });
    appendMessage(message, 'user');
    userInputElement.value = ''; // Clear input field

    // Send message to backend
    const response = await sendMessageToBackend(message);
});

async function sendMessageToBackend(message) {
    const data = {
        message: message,
        chatHistory: chat_history
    };

    axios.post('http://127.0.0.1:5000/chat', data)
        .then((response) => {
            console.log(response.data.suggestion);

            //add to the chat history
            chat_history.push({ message: response.data.suggestion, role: 'Chatbot' });

            // Append bot response to chat history
            appendMessage(response.data.suggestion, 'bot');
            return response.data.suggestion;
        })
}

function appendMessage(message, role) {
    const messageElement = document.createElement('div');
    messageElement.classList.add('message');
    messageElement.classList.add(role === 'user' ? 'user-message' : 'bot-message');
    messageElement.textContent = message;
    chatHistoryElement.appendChild(messageElement);

    // console.log(messageElement.textContent);
    chatHistoryElement.scrollTop = chatHistoryElement.scrollHeight; // Scroll to bottom
}