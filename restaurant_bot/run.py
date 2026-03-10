from app import create_app, socketio
from app.routes import register_routes

# Initialize Flask app
app = create_app()

# Register routes with the app instance
register_routes(app)

if __name__ == '__main__':
    print("Starting Gaburger Web App with SocketIO on port 5000...")
    socketio.run(app, host='0.0.0.0', port=5000, allow_unsafe_werkzeug=True, debug=True)
