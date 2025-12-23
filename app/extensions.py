from flask_sqlalchemy import SQLAlchemy
from flask_socketio import SocketIO
from flask_migrate import Migrate
from flask_login import LoginManager
from flask_cors import CORS

db = SQLAlchemy()
socketio = SocketIO()
migrate = Migrate()
login_manager = LoginManager()
cors = CORS()

login_manager.login_view = 'auth.login'
