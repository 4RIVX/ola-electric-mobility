import openai
from app.config import Config

def get_chatbot_response(user_message, language='en'):
    """
    AI chatbot using OpenAI GPT
    Supports Tamil, Hindi, English
    """
    
    system_prompt = """You are an Ola Electric customer support assistant.
    Help users with:
    - Booking test rides
    - Answering EV technology questions
    - Troubleshooting vehicle issues
    - Providing information about models and features
    
    Be helpful, friendly, and concise."""
    
    # Language-specific prompts
    if language == 'ta':
        system_prompt += " Respond in Tamil."
    elif language == 'hi':
        system_prompt += " Respond in Hindi."
    
    try:
        # For demo, return predefined responses
        # In production, use OpenAI API
        responses = {
            'test ride': 'You can book a test ride by visiting our Experience Centers or through our mobile app. Select your preferred model, date, and location.',
            'not turning on': 'If your scooter is not turning on, please check: 1) Battery charge level, 2) Power switch is ON, 3) Side stand is up. If issue persists, contact our service center.',
            'range': 'Ola S1 Pro offers 181 km range, S1 Air offers 101 km, and S1 X offers 151 km on a single charge.',
        }
        
        for key in responses:
            if key in user_message.lower():
                return {'response': responses[key], 'language': language}
        
        return {
            'response': 'I can help you with test rides, vehicle features, troubleshooting, and more. What would you like to know?',
            'language': language
        }
    
    except Exception as e:
        return {'response': 'Sorry, I encountered an error. Please try again.', 'error': str(e)}
