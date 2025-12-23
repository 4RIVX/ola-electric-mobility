import os
from datetime import timedelta

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key-here'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///ola_electric.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # JWT Configuration
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-key'
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
    
    # AI/ML API Keys
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    
    # IoT Configuration
    MQTT_BROKER_URL = os.environ.get('MQTT_BROKER_URL') or 'mqtt.eclipseprojects.io'
    MQTT_BROKER_PORT = int(os.environ.get('MQTT_BROKER_PORT', 1883))
    
    # Blockchain
    BLOCKCHAIN_NETWORK = os.environ.get('BLOCKCHAIN_NETWORK') or 'ethereum'
    
    # File Upload
    UPLOAD_FOLDER = 'app/static/uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size
