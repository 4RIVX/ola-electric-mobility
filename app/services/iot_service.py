"""
IoT Service for Vehicle Telemetry Management
Handles MQTT communication with electric vehicles
"""

import paho.mqtt.client as mqtt
import json
import logging
from datetime import datetime
from app.models import Telemetry, Vehicle
from app.extensions import db, socketio
from flask import current_app
import threading

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class IoTService:
    """
    IoT Service for managing vehicle telemetry via MQTT
    Integrates with Flask-SocketIO for real-time updates
    """
    
    def __init__(self, app=None):
        self.client = None
        self.app = app
        self.is_connected = False
        
        if app:
            self.init_app(app)
    
    def init_app(self, app):
        """Initialize IoT service with Flask app context"""
        self.app = app
        
        # MQTT Configuration from app config
        self.broker_url = app.config.get('MQTT_BROKER_URL', 'mqtt.eclipseprojects.io')
        self.broker_port = app.config.get('MQTT_BROKER_PORT', 1883)
        self.topic_prefix = 'ola-electric/vehicles'
        
        # Initialize MQTT client
        self.client = mqtt.Client(client_id="ola_backend_service")
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
        
        # Start MQTT connection in background thread
        self.start_mqtt_connection()
    
    def start_mqtt_connection(self):
        """Start MQTT connection in a background thread"""
        def connect():
            try:
                logger.info(f"Connecting to MQTT broker: {self.broker_url}:{self.broker_port}")
                self.client.connect(self.broker_url, self.broker_port, 60)
                self.client.loop_start()
            except Exception as e:
                logger.error(f"Failed to connect to MQTT broker: {str(e)}")
        
        thread = threading.Thread(target=connect, daemon=True)
        thread.start()
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback when connected to MQTT broker"""
        if rc == 0:
            logger.info("✅ Connected to MQTT broker successfully")
            self.is_connected = True
            
            # Subscribe to all vehicle telemetry topics
            self.client.subscribe(f"{self.topic_prefix}/+/telemetry")
            self.client.subscribe(f"{self.topic_prefix}/+/alerts")
            self.client.subscribe(f"{self.topic_prefix}/+/diagnostics")
            
            logger.info(f"📡 Subscribed to: {self.topic_prefix}/+/*")
        else:
            logger.error(f"❌ Connection failed with code: {rc}")
            self.is_connected = False
    
    def on_disconnect(self, client, userdata, rc):
        """Callback when disconnected from MQTT broker"""
        logger.warning(f"⚠️ Disconnected from MQTT broker (code: {rc})")
        self.is_connected = False
        
        if rc != 0:
            logger.info("Attempting to reconnect...")
            try:
                self.client.reconnect()
            except Exception as e:
                logger.error(f"Reconnection failed: {str(e)}")
    
    def on_message(self, client, userdata, msg):
        """
        Callback when message received from MQTT broker
        Handles real-time telemetry data from vehicles
        """
        try:
            topic = msg.topic
            payload = json.loads(msg.payload.decode())
            
            logger.info(f"📨 Received message on topic: {topic}")
            
            # Extract vehicle ID from topic (e.g., ola-electric/vehicles/123/telemetry)
            topic_parts = topic.split('/')
            vehicle_id = int(topic_parts[2])
            message_type = topic_parts[3]
            
            # Process different message types
            if message_type == 'telemetry':
                self.process_telemetry(vehicle_id, payload)
            elif message_type == 'alerts':
                self.process_alerts(vehicle_id, payload)
            elif message_type == 'diagnostics':
                self.process_diagnostics(vehicle_id, payload)
            
        except Exception as e:
            logger.error(f"Error processing MQTT message: {str(e)}")
    
    def process_telemetry(self, vehicle_id, payload):
        """
        Process telemetry data from vehicle
        Saves to database and broadcasts via WebSocket
        """
        with self.app.app_context():
            try:
                # Verify vehicle exists
                vehicle = Vehicle.query.get(vehicle_id)
                if not vehicle:
                    logger.warning(f"Vehicle {vehicle_id} not found in database")
                    return
                
                # Create telemetry record
                telemetry = Telemetry(
                    vehicle_id=vehicle_id,
                    battery_percentage=payload.get('battery_percentage'),
                    latitude=payload.get('latitude'),
                    longitude=payload.get('longitude'),
                    speed=payload.get('speed', 0),
                    motor_temperature=payload.get('motor_temperature'),
                    distance_traveled=payload.get('distance_traveled', 0),
                    timestamp=datetime.utcnow()
                )
                
                db.session.add(telemetry)
                db.session.commit()
                
                logger.info(f"✅ Telemetry saved for vehicle {vehicle_id}")
                
                # Broadcast to connected clients via WebSocket
                telemetry_data = {
                    'vehicle_id': vehicle_id,
                    'battery_percentage': telemetry.battery_percentage,
                    'latitude': telemetry.latitude,
                    'longitude': telemetry.longitude,
                    'speed': telemetry.speed,
                    'motor_temperature': telemetry.motor_temperature,
                    'distance_traveled': telemetry.distance_traveled,
                    'timestamp': telemetry.timestamp.isoformat()
                }
                
                socketio.emit('telemetry_update', telemetry_data, namespace='/telemetry')
                
                # Check for critical alerts
                self.check_critical_conditions(vehicle_id, telemetry_data)
                
            except Exception as e:
                db.session.rollback()
                logger.error(f"Error saving telemetry: {str(e)}")
    
    def process_alerts(self, vehicle_id, payload):
        """Process alert messages from vehicle"""
        logger.warning(f"🚨 Alert from vehicle {vehicle_id}: {payload.get('message')}")
        
        # Broadcast alert to connected clients
        alert_data = {
            'vehicle_id': vehicle_id,
            'alert_type': payload.get('type'),
            'message': payload.get('message'),
            'severity': payload.get('severity', 'medium'),
            'timestamp': datetime.utcnow().isoformat()
        }
        
        socketio.emit('vehicle_alert', alert_data, namespace='/telemetry')
    
    def process_diagnostics(self, vehicle_id, payload):
        """Process diagnostic data from vehicle"""
        with self.app.app_context():
            logger.info(f"🔧 Diagnostics from vehicle {vehicle_id}")
            
            # Check if maintenance is needed
            if payload.get('maintenance_required'):
                from app.models import Maintenance
                
                maintenance = Maintenance(
                    vehicle_id=vehicle_id,
                    service_type='Auto-detected',
                    description=payload.get('diagnostic_message'),
                    scheduled_date=datetime.utcnow(),
                    completed=False
                )
                
                db.session.add(maintenance)
                db.session.commit()
                
                logger.info(f"✅ Auto-scheduled maintenance for vehicle {vehicle_id}")
    
    def check_critical_conditions(self, vehicle_id, telemetry_data):
        """Check for critical conditions and send alerts"""
        alerts = []
        
        # Low battery alert
        if telemetry_data['battery_percentage'] < 20:
            alerts.append({
                'type': 'low_battery',
                'severity': 'high',
                'message': f"Low battery: {telemetry_data['battery_percentage']:.1f}%"
            })
        
        # High temperature alert
        if telemetry_data['motor_temperature'] > 70:
            alerts.append({
                'type': 'high_temperature',
                'severity': 'critical',
                'message': f"Motor temperature high: {telemetry_data['motor_temperature']:.1f}°C"
            })
        
        # Overspeed alert
        if telemetry_data['speed'] > 100:
            alerts.append({
                'type': 'overspeed',
                'severity': 'medium',
                'message': f"Speed exceeds safe limit: {telemetry_data['speed']:.1f} km/h"
            })
        
        # Broadcast alerts
        for alert in alerts:
            alert['vehicle_id'] = vehicle_id
            alert['timestamp'] = datetime.utcnow().isoformat()
            socketio.emit('critical_alert', alert, namespace='/telemetry')
            logger.warning(f"🚨 Critical Alert: {alert['message']}")
    
    def publish_command(self, vehicle_id, command, data=None):
        """
        Publish command to vehicle (OTA updates, remote control)
        """
        if not self.is_connected:
            logger.error("Cannot publish: MQTT client not connected")
            return False
        
        try:
            topic = f"{self.topic_prefix}/{vehicle_id}/commands"
            
            payload = {
                'command': command,
                'data': data or {},
                'timestamp': datetime.utcnow().isoformat()
            }
            
            result = self.client.publish(topic, json.dumps(payload), qos=1)
            
            if result.rc == mqtt.MQTT_ERR_SUCCESS:
                logger.info(f"✅ Command '{command}' sent to vehicle {vehicle_id}")
                return True
            else:
                logger.error(f"❌ Failed to send command to vehicle {vehicle_id}")
                return False
                
        except Exception as e:
            logger.error(f"Error publishing command: {str(e)}")
            return False
    
    def request_ota_update(self, vehicle_id, firmware_version):
        """Request OTA (Over-The-Air) firmware update for vehicle"""
        return self.publish_command(
            vehicle_id,
            'ota_update',
            {'firmware_version': firmware_version}
        )
    
    def remote_lock(self, vehicle_id):
        """Send remote lock command to vehicle"""
        return self.publish_command(vehicle_id, 'lock')
    
    def remote_unlock(self, vehicle_id):
        """Send remote unlock command to vehicle"""
        return self.publish_command(vehicle_id, 'unlock')
    
    def request_diagnostics(self, vehicle_id):
        """Request full diagnostic scan from vehicle"""
        return self.publish_command(vehicle_id, 'diagnostics')
    
    def disconnect(self):
        """Disconnect from MQTT broker"""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            logger.info("Disconnected from MQTT broker")


# Global IoT service instance
iot_service = IoTService()


# Helper functions for easy access
def get_iot_service():
    """Get the global IoT service instance"""
    return iot_service


def simulate_vehicle_telemetry(vehicle_id):
    """
    Simulate telemetry data for testing (when no real IoT device)
    """
    import random
    
    telemetry_data = {
        'battery_percentage': random.uniform(20, 100),
        'latitude': 12.9716 + random.uniform(-0.05, 0.05),
        'longitude': 77.5946 + random.uniform(-0.05, 0.05),
        'speed': random.uniform(0, 80),
        'motor_temperature': random.uniform(40, 75),
        'distance_traveled': random.uniform(0, 150)
    }
    
    # Publish to MQTT topic (simulating IoT device)
    topic = f"ola-electric/vehicles/{vehicle_id}/telemetry"
    iot_service.client.publish(topic, json.dumps(telemetry_data))
    
    return telemetry_data
