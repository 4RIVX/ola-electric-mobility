from flask import jsonify, request
from flask_login import login_required, current_user
from app.blueprints.api import api_bp
from app.models import Vehicle, ChargingStation, Telemetry
from app.extensions import db
from datetime import datetime

@api_bp.route('/status')
def status():
    """API status check"""
    return jsonify({
        'status': 'ok',
        'message': 'Ola Electric API is running',
        'version': '1.0.0',
        'timestamp': datetime.utcnow().isoformat()
    })


@api_bp.route('/vehicles', methods=['GET'])
@login_required
def get_vehicles():
    """Get user's vehicles"""
    vehicles = Vehicle.query.filter_by(user_id=current_user.id).all()
    
    return jsonify({
        'success': True,
        'vehicles': [{
            'id': v.id,
            'model_name': v.model_name,
            'vehicle_number': v.vehicle_number,
            'range_km': v.range_km,
            'battery_capacity': v.battery_capacity,
            'color': v.color
        } for v in vehicles]
    })


@api_bp.route('/vehicles', methods=['POST'])
@login_required
def add_vehicle():
    """Register a new vehicle"""
    data = request.get_json()
    
    try:
        vehicle = Vehicle(
            user_id=current_user.id,
            model_name=data.get('model_name'),
            vehicle_number=data.get('vehicle_number'),
            battery_capacity=data.get('battery_capacity', 3.97),
            range_km=data.get('range_km', 181),
            color=data.get('color', 'Black'),
            purchase_date=datetime.utcnow()
        )
        db.session.add(vehicle)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Vehicle added successfully',
            'vehicle_id': vehicle.id
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400


@api_bp.route('/telemetry/<int:vehicle_id>', methods=['GET'])
@login_required
def get_vehicle_telemetry(vehicle_id):
    """Get latest telemetry for a vehicle"""
    vehicle = Vehicle.query.get_or_404(vehicle_id)
    
    if vehicle.user_id != current_user.id:
        return jsonify({'error': 'Access denied'}), 403
    
    telemetry = Telemetry.query.filter_by(
        vehicle_id=vehicle_id
    ).order_by(Telemetry.timestamp.desc()).first()
    
    if not telemetry:
        return jsonify({'message': 'No telemetry data available'}), 404
    
    return jsonify({
        'success': True,
        'telemetry': {
            'battery_percentage': telemetry.battery_percentage,
            'speed': telemetry.speed,
            'motor_temperature': telemetry.motor_temperature,
            'latitude': telemetry.latitude,
            'longitude': telemetry.longitude,
            'distance_traveled': telemetry.distance_traveled,
            'timestamp': telemetry.timestamp.isoformat()
        }
    })


@api_bp.route('/telemetry', methods=['POST'])
def submit_telemetry():
    """Submit telemetry data (for IoT devices)"""
    data = request.get_json()
    
    # TODO: Add authentication for IoT devices
    
    try:
        telemetry = Telemetry(
            vehicle_id=data.get('vehicle_id'),
            battery_percentage=data.get('battery_percentage'),
            speed=data.get('speed'),
            motor_temperature=data.get('motor_temperature'),
            latitude=data.get('latitude'),
            longitude=data.get('longitude'),
            distance_traveled=data.get('distance_traveled'),
            timestamp=datetime.fromisoformat(data.get('timestamp')) if data.get('timestamp') else datetime.utcnow()
        )
        db.session.add(telemetry)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Telemetry data recorded'
        }), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': str(e)
        }), 400


@api_bp.route('/stations', methods=['GET'])
def get_stations():
    """Get all charging stations"""
    stations = ChargingStation.query.filter_by(operational=True).all()
    
    return jsonify({
        'success': True,
        'stations': [{
            'id': s.id,
            'name': s.name,
            'latitude': s.latitude,
            'longitude': s.longitude,
            'available_slots': s.available_slots,
            'total_slots': s.total_slots,
            'charging_rate': s.charging_rate
        } for s in stations]
    })


@api_bp.route('/health')
def health():
    """Health check endpoint"""
    try:
        # Check database connection
        db.session.execute('SELECT 1')
        db_status = 'healthy'
    except:
        db_status = 'unhealthy'
    
    return jsonify({
        'status': 'ok',
        'database': db_status,
        'timestamp': datetime.utcnow().isoformat()
    })
