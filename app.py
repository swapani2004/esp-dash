from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(__name__)

events = []  # In-memory, last 100 pulses

@app.route('/signal', methods=['POST'])
def receive_signal():
    ts = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
    events.append(ts)
    if len(events) > 100:
        events.pop(0)
    print(f"Signal received at {ts}")
    return jsonify({"status": "ok", "received_at": ts}), 200

@app.route('/events', methods=['GET'])
def get_events():
    return jsonify({
        "latest": events[-1] if events else None,
        "history": list(reversed(events))
    })

@app.route('/')
def dashboard():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)