from flask import Flask, render_template, request, jsonify
from config import Config
from logger import JSONDatabase
from alerts import AlertManager
import traceback
import json

app = Flask(__name__)

# Initialize our JSON files on startup
JSONDatabase.initialize()

# ==========================================
# FRONTEND ROUTES (HTML)
# ==========================================
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/history')
def history():
    return render_template('history.html')

# ==========================================
# BACKEND APIs (Used by Agents and Dashboard)
# ==========================================
@app.route('/api/update', methods=['POST'])
def api_update():
    try:
        data = request.get_json()
        if not data or 'device_id' not in data:
            return jsonify({"status": "error", "message": "Invalid payload"}), 400

        device_id = data['device_id']
        
        # 1. Update current state
        JSONDatabase.update_device(device_id, data)
        
        # 2. Add to history logs
        JSONDatabase.add_history_log(data)

        # 3. Evaluate Alerts
        AlertManager.check_and_store(data)

        return jsonify({"status": "success", "message": f"Data recorded for {device_id}"}), 200

    except Exception as e:
        print(f"\n--- ERROR SAVING DATA ---")
        traceback.print_exc()
        print("-------------------------\n")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/devices', methods=['GET'])
def api_devices():
    devices = JSONDatabase.read_json(Config.DEVICES_FILE)
    return jsonify(devices), 200

@app.route('/api/history', methods=['GET'])
def api_history():
    """Returns the historical system logs."""
    history_data = JSONDatabase.read_json(Config.HISTORY_FILE)
    # Reverse to send newest first
    return jsonify(history_data[::-1]), 200

@app.route('/api/alerts', methods=['GET'])
def api_alerts():
    """Returns the recent system alerts."""
    alerts_data = JSONDatabase.read_json(Config.ALERTS_FILE)
    return jsonify(alerts_data), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)