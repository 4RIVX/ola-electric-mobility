

// Chatbot functionality - Working Version
console.log('Chatbot.js loaded');

document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM Content Loaded - Chatbot.js');
    
    const chatbotInput = document.getElementById('chatbot-input');
    const chatbotSend = document.getElementById('chatbot-send');
    const chatbotMessages = document.getElementById('chatbot-messages');
    
    console.log('Chatbot input elements:', {
        input: !!chatbotInput,
        send: !!chatbotSend,
        messages: !!chatbotMessages
    });
    
    if (chatbotSend) {
        chatbotSend.addEventListener('click', function(e) {
            e.preventDefault();
            console.log('Send button clicked');
            sendMessage();
        });
    } else {
        console.error('Send button not found!');
    }
    
    if (chatbotInput) {
        chatbotInput.addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                e.preventDefault();
                console.log('Enter key pressed');
                sendMessage();
            }
        });
    } else {
        console.error('Input field not found!');
    }
    
    // Add initial greeting with delay
    setTimeout(() => {
        if (chatbotMessages && chatbotMessages.children.length === 1) {
            addMessage('💡 Hi! Ask me anything: models, prices, features, charging stations, test rides, EMI options, and more! 💚', 'bot');
        }
    }, 2000);
});

function sendMessage() {
    console.log('sendMessage() called');
    
    const input = document.getElementById('chatbot-input');
    const messagesDiv = document.getElementById('chatbot-messages');
    
    if (!input || !messagesDiv) {
        console.error('Input or messages div not found');
        return;
    }
    
    const message = input.value.trim();
    console.log('Message text:', message);
    
    if (!message) {
        console.log('Empty message, returning');
        return;
    }
    
    // Add user message
    addMessage(message, 'user');
    input.value = '';
    
    // Scroll to bottom
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
    
    // Show typing indicator
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot-message typing-indicator';
    typingDiv.id = 'typing-indicator';
    typingDiv.innerHTML = '<p>⚡ Typing<span class="dots">...</span></p>';
    messagesDiv.appendChild(typingDiv);
    messagesDiv.scrollTop = messagesDiv.scrollHeight;
    
    // Simulate bot response
    setTimeout(() => {
        const typingElement = document.getElementById('typing-indicator');
        if (typingElement) {
            typingElement.remove();
        }
        const response = getBotResponse(message);
        addMessage(response, 'bot');
        messagesDiv.scrollTop = messagesDiv.scrollHeight;
    }, 1000);
}

function addMessage(text, sender) {
    console.log('Adding message:', sender, text.substring(0, 50) + '...');
    
    const messagesDiv = document.getElementById('chatbot-messages');
    if (!messagesDiv) {
        console.error('Messages div not found');
        return;
    }
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const timestamp = new Date().toLocaleTimeString('en-IN', { 
        hour: '2-digit', 
        minute: '2-digit' 
    });
    
    messageDiv.innerHTML = `
        <p>${text}</p>
        <span class="message-time">${timestamp}</span>
    `;
    messagesDiv.appendChild(messageDiv);
}

function getBotResponse(message) {
    const msg = message.toLowerCase();
    console.log('Getting response for:', msg);
    
    // ===== GREETINGS =====
    if (msg.match(/^(hi|hello|hey|hola|namaste)$/)) {
        return '👋 Hello! Welcome to Ola Electric! ⚡\n\nHow can I help you today?';
    }
    
    // ===== MODELS =====
    else if (msg.includes('s1 pro')) {
        return '🏍️ **Ola S1 Pro**\n\n💰 ₹1,49,999\n🔋 Range: 181 km\n⚡ Top Speed: 116 km/h\n🚀 0-40: 3 sec\n\nPerfect for speed lovers! Want more details?';
    }
    else if (msg.includes('s1 air')) {
        return '🛵 **Ola S1 Air**\n\n💰 ₹1,19,999\n🔋 Range: 101 km\n⚡ Top Speed: 90 km/h\n\nGreat for daily commute! Need more info?';
    }
    else if (msg.includes('s1 x')) {
        return '⚡ **Ola S1 X**\n\n💰 ₹89,999\n🔋 Range: 151 km\n⚡ Top Speed: 85 km/h\n\nBest budget option! Interested?';
    }
    else if (msg.includes('model') || msg.includes('scooter')) {
        return '🛵 **Our Models:**\n\n1. S1 Pro - ₹1,49,999 (181km)\n2. S1 Air - ₹1,19,999 (101km)\n3. S1 X - ₹89,999 (151km)\n\nWhich one interests you?';
    }
    
    // ===== PRICING =====
    else if (msg.includes('price') || msg.includes('cost')) {
        return '💰 **Pricing:**\n\n• S1 X: ₹89,999\n• S1 Air: ₹1,19,999\n• S1 Pro: ₹1,49,999\n\nGovernment subsidy can reduce price by ₹20,000!';
    }
    
    // ===== RANGE & BATTERY =====
    else if (msg.includes('range') || msg.includes('battery')) {
        return '🔋 **Range:**\n\n• S1 Pro: 181 km\n• S1 X: 151 km\n• S1 Air: 101 km\n\nAll have 3-year battery warranty!';
    }
    
    // ===== CHARGING =====
    else if (msg.includes('charging') || msg.includes('charge')) {
        return '⚡ **Charging:**\n\n🏠 Home: 4.5-6.5 hours\n⚡ Fast: 50% in 18 mins\n📍 200+ stations\n💰 Cost: ₹15-25/full charge';
    }
    
    // ===== SPEED =====
    else if (msg.includes('speed') || msg.includes('fast')) {
        return '🏍️ **Top Speeds:**\n\n• S1 Pro: 116 km/h\n• S1 Air: 90 km/h\n• S1 X: 85 km/h\n\n0-40 in just 3 seconds! 🚀';
    }
    
    // ===== FEATURES =====
    else if (msg.includes('feature')) {
        return '✨ **Features:**\n\n📱 App connectivity\n🗺️ Navigation\n🎵 Music\n🔊 Voice assist\n🔄 Reverse mode\n🔐 GPS tracking';
    }
    
    // ===== BOOKING =====
    else if (msg.includes('book') || msg.includes('buy')) {
        return '🛒 **Book Now:**\n\n1. Choose model\n2. Select color\n3. Pay ₹499 booking\n4. Delivery in 7-10 days!\n\nVisit our AI Recommend page!';
    }
    
    // ===== TEST RIDE =====
    else if (msg.includes('test') || msg.includes('ride')) {
        return '🏍️ **FREE Test Ride:**\n\n📍 500+ locations\n⏱️ 30 minutes\n❌ No obligation\n\nBook via app or website!';
    }
    
    // ===== EMI =====
    else if (msg.includes('emi') || msg.includes('loan')) {
        return '💳 **EMI:**\n\n📊 From ₹2,999/month\n⏱️ 12-48 months\n⚡ Instant approval\n🎁 0% interest offers\n\nDown payment: ₹9,999';
    }
    
    // ===== WARRANTY =====
    else if (msg.includes('warranty')) {
        return '✅ **Warranty:**\n\n🏍️ Vehicle: 3 years\n🔋 Battery: 3 years/50,000km\n⚙️ Motor: 3 years\n🚑 24x7 roadside assistance';
    }
    
    // ===== SERVICE =====
    else if (msg.includes('service') || msg.includes('maintenance')) {
        return '🔧 **Service:**\n\n💰 ~₹1,500/year\n📍 500+ centers\n🏠 Doorstep available\n\nNo oil changes needed! ✅';
    }
    
    // ===== SAVINGS =====
    else if (msg.includes('save') || msg.includes('saving')) {
        return '💰 **Savings vs Petrol:**\n\n📊 ₹0.50/km vs ₹2.50/km\n💵 Save ₹40,000+/year\n🔧 Maintenance: ₹1,500 vs ₹8,000\n\nTotal: ₹46,500/year! 🎯';
    }
    
    // ===== CONTACT =====
    else if (msg.includes('contact') || msg.includes('phone')) {
        return '📞 **Contact:**\n\n☎️ 1800-123-4567\n📧 support@olaelectric.com\n💬 24x7 chat\n📱 WhatsApp: +91-9876543210';
    }
    
    // ===== COLORS =====
    else if (msg.includes('color') || msg.includes('colour')) {
        return '🎨 **Colors:**\n\n1. Neo Mint 🌊\n2. Coral Glam 🌸\n3. Jet Black ⚫\n4. White ⚪\n5. Silver 💎\n6. Blue 💙\n7. Red ❤️\n\nCheck AR Preview!';
    }
    
    // ===== THANKS =====
    else if (msg.includes('thank')) {
        return '😊 You\'re welcome!\n\nAnything else you\'d like to know? 💚';
    }
    
    // ===== BYE =====
    else if (msg.includes('bye') || msg.includes('goodbye')) {
        return '👋 Thank you for visiting!\n\n⚡ Ride green, ride smart!\n\nSee you soon! 🌟';
    }
    
    // ===== DEFAULT =====
    else {
        return '🤔 I can help with:\n\n🛵 Models & Specs\n💰 Pricing & EMI\n🔋 Battery & Range\n⚡ Charging\n🏍️ Test Rides\n📞 Contact\n\nWhat would you like to know? 💚';
    }
}

// Add CSS for typing indicator
const style = document.createElement('style');
style.textContent = `
    .typing-indicator .dots::after {
        content: '...';
        animation: blink 1.4s infinite;
    }
    
    @keyframes blink {
        0%, 20% { opacity: 0; }
        50% { opacity: 1; }
        100% { opacity: 0; }
    }
`;
document.head.appendChild(style);

console.log('Chatbot.js fully loaded');