from flask import Flask
from flask_socketio import SocketIO, emit

app = Flask(__name__)
socketio = SocketIO(app)

@socketio.on("send_message")
def handle_message(data):
    user = data["username"]
    msg = data["message"]
    emit("new_message", [user ,msg],broadcast = True, include_self=False)

socketio.run(app,host="0.0.0.0",port=5000,debug=True)