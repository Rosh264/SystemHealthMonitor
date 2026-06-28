import json
import os
from config import Config
from datetime import datetime

class JSONDatabase:
    @staticmethod
    def initialize():
        """Creates directories and empty JSON files if they don't exist."""
        os.makedirs(Config.DATA_DIR, exist_ok=True)
        os.makedirs(Config.LOG_DIR, exist_ok=True)

        files_to_check = [
            (Config.DEVICES_FILE, {}), 
            (Config.ALERTS_FILE, []), 
            (Config.HISTORY_FILE, [])
        ]

        for filepath, default_data in files_to_check:
            if not os.path.exists(filepath):
                with open(filepath, 'w') as f:
                    json.dump(default_data, f, indent=4)

    @staticmethod
    def read_json(filepath):
        try:
            with open(filepath, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {} if filepath == Config.DEVICES_FILE else []

    @staticmethod
    def write_json(filepath, data):
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)

    @staticmethod
    def update_device(device_id, device_data):
        """Updates the current state of a device in devices.json"""
        devices = JSONDatabase.read_json(Config.DEVICES_FILE)
        device_data['last_seen'] = datetime.now().isoformat()
        devices[device_id] = device_data
        JSONDatabase.write_json(Config.DEVICES_FILE, devices)

    @staticmethod
    def add_history_log(device_data):
        """Appends to history and enforces the 1000 log limit."""
        history = JSONDatabase.read_json(Config.HISTORY_FILE)
        
        # Add timestamp to the record
        record = {**device_data, "timestamp": datetime.now().isoformat()}
        history.append(record)

        # Enforce maximum logs limit
        if len(history) > Config.MAX_HISTORY_LOGS:
            history = history[-Config.MAX_HISTORY_LOGS:]

        JSONDatabase.write_json(Config.HISTORY_FILE, history)