import json
import os
from config import Config
from datetime import datetime
import logging

class AlertManager:
    # Production thresholds
    THRESHOLDS = {
        "cpu": 80.0,
        "ram": 90.0,
        "disk": 90.0,
        "battery": 20.0
    }

    @staticmethod
    def check_and_store(device_data):
        """Evaluates telemetry data against thresholds and stores violations."""
        alerts = []
        device_id = device_data.get("device_id")
        
        # 1. Evaluate metrics
        if device_data["cpu"]["percent"] > AlertManager.THRESHOLDS["cpu"]:
            alerts.append({"device": device_id, "type": "CPU", "message": f"CPU usage critical: {device_data['cpu']['percent']}%", "level": "critical"})
            
        if device_data["ram"]["percent"] > AlertManager.THRESHOLDS["ram"]:
            alerts.append({"device": device_id, "type": "RAM", "message": f"RAM usage critical: {device_data['ram']['percent']}%", "level": "critical"})
        
        if device_data["disk"]["percent"] > AlertManager.THRESHOLDS["disk"]:
            alerts.append({"device": device_id, "type": "Disk", "message": f"Disk usage high: {device_data['disk']['percent']}%", "level": "warning"})

        if device_data["battery"]["percent"] < AlertManager.THRESHOLDS["battery"] and not device_data["battery"]["charging"]:
            alerts.append({"device": device_id, "type": "Battery", "message": f"Battery low: {device_data['battery']['percent']}%", "level": "warning"})

        if not alerts:
            return # System is healthy, exit early

        # 2. Store alerts safely
        try:
            with open(Config.ALERTS_FILE, 'r') as f:
                existing_alerts = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            existing_alerts = []

        now = datetime.now().isoformat()
        for alert in alerts:
            alert["timestamp"] = now
            existing_alerts.insert(0, alert) # Insert at the top (newest first)
            logging.warning(f"ALERT GENERATED: {alert['message']} on {device_id}")

        # Keep only the last 100 alerts to prevent file bloat
        existing_alerts = existing_alerts[:100]

        with open(Config.ALERTS_FILE, 'w') as f:
            json.dump(existing_alerts, f, indent=4)