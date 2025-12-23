// Main JavaScript for Ola Electric App
console.log('Main.js loaded');

document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM Content Loaded - Main.js');
    
    // Flash message auto-dismiss
    const alerts = document.querySelectorAll('.alert');
    console.log('Found alerts:', alerts.length);
    
    alerts.forEach(alert => {
        const closeBtn = alert.querySelector('.alert-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', function() {
                alert.style.animation = 'fadeOut 0.5s';
                setTimeout(() => alert.remove(), 500);
            });
        }
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            if (alert.parentElement) {
                alert.style.animation = 'fadeOut 0.5s';
                setTimeout(() => alert.remove(), 500);
            }
        }, 5000);
    });
    
    // Chatbot toggle
    const chatbotToggle = document.getElementById('chatbot-toggle');
    const chatbotWidget = document.getElementById('chatbot-widget');
    const chatbotClose = document.getElementById('chatbot-close');
    
    console.log('Chatbot elements found:', {
        toggle: !!chatbotToggle,
        widget: !!chatbotWidget,
        close: !!chatbotClose
    });
    
    if (chatbotToggle && chatbotWidget) {
        chatbotToggle.addEventListener('click', function(e) {
            e.preventDefault();
            console.log('Chatbot toggle clicked');
            chatbotWidget.classList.toggle('hidden');
            
            if (!chatbotWidget.classList.contains('hidden')) {
                const input = document.getElementById('chatbot-input');
                if (input) {
                    setTimeout(() => input.focus(), 100);
                }
            }
        });
    } else {
        console.error('Chatbot toggle or widget not found!');
    }
    
    if (chatbotClose && chatbotWidget) {
        chatbotClose.addEventListener('click', function(e) {
            e.preventDefault();
            console.log('Chatbot close clicked');
            chatbotWidget.classList.add('hidden');
        });
    }
    
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});

// Utility functions
const OlaElectric = {
    showToast: function(message, type = 'info') {
        const flashMessages = document.querySelector('.flash-messages') || this.createFlashContainer();
        
        const alert = document.createElement('div');
        alert.className = `alert alert-${type}`;
        alert.innerHTML = `
            ${message}
            <button class="alert-close">&times;</button>
        `;
        
        flashMessages.appendChild(alert);
        
        const closeBtn = alert.querySelector('.alert-close');
        closeBtn.addEventListener('click', () => alert.remove());
        
        setTimeout(() => alert.remove(), 5000);
    },
    
    createFlashContainer: function() {
        const container = document.createElement('div');
        container.className = 'flash-messages';
        document.body.appendChild(container);
        return container;
    }
};

console.log('Main.js fully loaded');
