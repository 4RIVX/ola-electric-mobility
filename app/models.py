from app.extensions import db
from flask_login import UserMixin
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255))
    phone = db.Column(db.String(15))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    vehicles = db.relationship('Vehicle', backref='owner', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Vehicle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    model_name = db.Column(db.String(100), nullable=False)
    vehicle_number = db.Column(db.String(20), unique=True)
    battery_capacity = db.Column(db.Float)
    range_km = db.Column(db.Integer)
    color = db.Column(db.String(30))
    purchase_date = db.Column(db.DateTime)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    
    telemetry = db.relationship('Telemetry', backref='vehicle', lazy=True)
    maintenance = db.relationship('Maintenance', backref='vehicle', lazy=True)

class Telemetry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey('vehicle.id'))
    battery_percentage = db.Column(db.Float)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    speed = db.Column(db.Float)
    motor_temperature = db.Column(db.Float)
    distance_traveled = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class ChargingStation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    total_slots = db.Column(db.Integer)
    available_slots = db.Column(db.Integer)
    charging_rate = db.Column(db.Float)
    operational = db.Column(db.Boolean, default=True)

class ChargingBooking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    station_id = db.Column(db.Integer, db.ForeignKey('charging_station.id'))
    booking_time = db.Column(db.DateTime)
    estimated_completion = db.Column(db.DateTime)
    status = db.Column(db.String(20))  # pending, active, completed

class Maintenance(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey('vehicle.id'))
    service_type = db.Column(db.String(100))
    description = db.Column(db.Text)
    scheduled_date = db.Column(db.DateTime)
    completed = db.Column(db.Boolean, default=False)
    blockchain_hash = db.Column(db.String(256))  # Blockchain warranty record

class Community(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    badges = db.Column(db.JSON)  # List of earned badges
    total_distance = db.Column(db.Float, default=0)
    eco_score = db.Column(db.Integer, default=0)
    rank = db.Column(db.Integer)
