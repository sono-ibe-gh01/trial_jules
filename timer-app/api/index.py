from flask import Flask, jsonify
import time

app = Flask(__name__)

start_time = None
is_running = False

@app.route('/')
def home():
    return 'Welcome to the Timer App!'

@app.route('/api/timer/start')
def start_timer():
    global start_time, is_running
    if not is_running:
        start_time = time.time()
        is_running = True
        return jsonify({"status": "Timer started"})
    else:
        return jsonify({"status": "Timer is already running"})

@app.route('/api/timer/status')
def timer_status():
    if is_running:
        elapsed_time = time.time() - start_time
        return jsonify({"status": "Timer is running", "elapsed_time": elapsed_time})
    else:
        return jsonify({"status": "Timer is not running"})

@app.route('/api/timer/stop')
def stop_timer():
    global is_running
    if is_running:
        is_running = False
        return jsonify({"status": "Timer stopped"})
    else:
        return jsonify({"status": "Timer is not running"})
