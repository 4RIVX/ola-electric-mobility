from flask import Blueprint

charging_bp = Blueprint('charging', __name__)

from app.blueprints.charging import routes
