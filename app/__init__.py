from flask import Flask
from app.config import Config
from app.extensions import db, socketio, migrate, login_manager, cors

# Import ALL blueprints
from app.blueprints.main import main_bp
from app.blueprints.auth import auth_bp
from app.blueprints.ai_recommend import ai_recommend_bp
from app.blueprints.telemetry import telemetry_bp
from app.blueprints.charging import charging_bp
from app.blueprints.admin import admin_bp
from app.blueprints.api import api_bp

# Import services that need initialization
from app.services.iot_service import iot_service
from app.services.blockchain_service import blockchain_service


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    socketio.init_app(app, cors_allowed_origins="*")
    migrate.init_app(app, db)
    login_manager.init_app(app)
    cors.init_app(app)
    
    # Configure Flask-Login
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please login to access this page.'
    login_manager.login_message_category = 'info'
    
    # User loader callback for Flask-Login
    from app.models import User
    
    @login_manager.user_loader
    def load_user(user_id):
        """Load user by ID for Flask-Login"""
        return User.query.get(int(user_id))
    
    # Initialize services
    with app.app_context():
        iot_service.init_app(app)
        blockchain_service.init_app(app)
    
    # Register blueprints
    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(ai_recommend_bp, url_prefix='/ai-recommend')
    app.register_blueprint(telemetry_bp, url_prefix='/telemetry')
    app.register_blueprint(charging_bp, url_prefix='/charging')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(api_bp, url_prefix='/api')
    
    return app
