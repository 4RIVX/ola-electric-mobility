from flask import render_template, jsonify, request
from flask_login import login_required, current_user
from flask_socketio import emit
from app.blueprints.telemetry import telemetry_bp
from app.models import Vehicle, Telemetry
from app.extensions import db, socketio
from datetime import datetime, timedelta

@telemetry_bp.route('/dashboard/<int:vehicle_id>')
@login_required
def dashboard(vehicle_id):
    """Real-time telemetry dashboard"""
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    
    # Check if vehicle belongs to current user
    if vehicle.user_id != current_user.id:
        return "Access denied", 403
    
    # Get latest telemetry
    latest_telemetry = Telemetry.query.filter_by(
        vehicle_id=vehicle_id
    ).order_by(Telemetry.timestamp.desc()).first()
    
    return render_template('telemetry_dashboard.html', 
                          vehicle=vehicle,
                          latest_telemetry=latest_telemetry)


@telemetry_bp.route('/api/telemetry/<int:vehicle_id>')
@login_required
def get_telemetry(vehicle_id):
    """Get latest telemetry data"""
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    
    if vehicle.user_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403
    
    telemetry = Telemetry.query.filter_by(
        vehicle_id=vehicle_id
    ).order_by(Telemetry.timestamp.desc()).first()
    
    if telemetry:
        return jsonify({
            'battery_percentage': telemetry.battery_percentage,
            'speed': telemetry.speed,
            'motor_temperature': telemetry.motor_temperature,
            'latitude': telemetry.latitude,
            'longitude': telemetry.longitude,
            'distance_traveled': telemetry.distance_traveled,
            'timestamp': telemetry.timestamp.isoformat()
        })
    else:
        # Return simulated data if no telemetry exists
        return jsonify({
            'battery_percentage': 85.0,
            'speed': 0.0,
            'motor_temperature': 35.0,
            'latitude': 12.9716,
            'longitude': 77.5946,
            'distance_traveled': 0.0,
            'timestamp': datetime.utcnow().isoformat()
        })


@telemetry_bp.route('/api/telemetry-history/<int:vehicle_id>')
@login_required
def telemetry_history(vehicle_id):
    """Get telemetry history for charts"""
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    
    if vehicle.user_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403
    
    # Get last 24 hours of data
    since = datetime.utcnow() - timedelta(hours=24)
    telemetry_data = Telemetry.query.filter(
        Telemetry.vehicle_id == vehicle_id,
        Telemetry.timestamp >= since
    ).order_by(Telemetry.timestamp).all()
    
    history = [{
        'timestamp': t.timestamp.isoformat(),
        'battery': t.battery_percentage,
        'speed': t.speed,
        'temperature': t.motor_temperature
    } for t in telemetry_data]
    
    return jsonify(history)


# WebSocket events for real-time updates
@socketio.on('request_telemetry', namespace='/telemetry')
def handle_telemetry_request(data):
    """Handle real-time telemetry request"""
    vehicle_id = data.get('vehicle_id')
    
    if not vehicle_id:
        return
    
    # Get latest telemetry
    telemetry = Telemetry.query.filter_by(
        vehicle_id=vehicle_id
    ).order_by(Telemetry.timestamp.desc()).first()
    
    if telemetry:
        emit('telemetry_update', {
            'battery_percentage': telemetry.battery_percentage,
            'speed': telemetry.speed,
            'motor_temperature': telemetry.motor_temperature,
            'latitude': telemetry.latitude,
            'longitude': telemetry.longitude,
            'distance_traveled': telemetry.distance_traveled,
            'timestamp': telemetry.timestamp.isoformat()
        })
    else:
        # Send simulated data
        import random
        emit('telemetry_update', {
            'battery_percentage': round(random.uniform(70, 95), 1),
            'speed': round(random.uniform(0, 60), 1),
            'motor_temperature': round(random.uniform(30, 50), 1),
            'latitude': 12.9716,
            'longitude': 77.5946,
            'distance_traveled': round(random.uniform(0, 100), 1),
            'timestamp': datetime.utcnow().isoformat()
        })
