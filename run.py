"""
Ola Electric Mobility Platform
Main application entry point
"""

from app import create_app
from app.extensions import socketio

# Create Flask application instance
app = create_app()

if __name__ == '__main__':
    # Run the application with SocketIO support
    print("\n" + "="*60)
    print("🚗 OLA ELECTRIC MOBILITY PLATFORM")
    print("="*60)
    print("📍 Server starting...")
    print("🌐 Access the app at: http://127.0.0.1:5000")
    print("🛑 Press CTRL+C to stop the server")
    print("="*60 + "\n")
    
    # Run with SocketIO (for real-time telemetry)
    socketio.run(
        app,
        host='127.0.0.1',
        port=5000,
        debug=True,
        use_reloader=True,
        log_output=True
    )
