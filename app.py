# Import necessary components from Flask and Flask-SocketIO
# 'request' is needed to access the unique session ID of each client
# 'emit' is used to send custom named events
from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit

# -----------------
# 1. INITIALIZATION
# -----------------
app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-very-secret-key-that-should-be-changed'
socketio = SocketIO(app)


# -----------------
# 2. ROUTES
# -----------------
@app.route('/')
def home():
    """Serves the main index.html file to the user."""
    return render_template('index.html')


# -----------------
# 3. SOCKETIO EVENT HANDLERS
# -----------------
@socketio.on('connect')
def handle_connect():
    """
    This event handler is automatically called when a new user connects.
    Its job is to send that specific user their unique session ID (sid).
    """
    # 'emit' sends an event named 'your_sid' only to the client that just connected.
    # We send an object containing their unique ID.
    emit('your_sid', {'sid': request.sid})
    print(f"Client connected with session ID: {request.sid}")

@socketio.on('message')
def handle_message(message):
    """
    This event handler is called when a client sends a 'message' event.
    It relays the message to all clients, but now includes the sender's ID.
    """
    print(f"Received encrypted message from {request.sid}, broadcasting...")

    # We emit a new custom event called 'new_message'.
    # The data sent is a dictionary (object) containing both the message
    # and the unique session ID of the person who sent it.
    emit('new_message', {
        'message': message,
        'sender_sid': request.sid
    }, broadcast=True)


# -----------------
# 4. SERVER RUNNER
# -----------------
if __name__ == '__main__':
    """
    This runs the application. It uses socketio.run() to start a server
    that can handle both regular web traffic and WebSocket connections.
    """
    socketio.run(app, debug=True)