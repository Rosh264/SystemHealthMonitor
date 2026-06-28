import time
import requests
import random
import logging
from monitor import SystemMonitor
from config import Config

# Configure professional logging instead of basic print statements
logging.basicConfig(level=logging.INFO, format='%(asctime)s - AGENT - %(levelname)s - %(message)s')

SERVER_URL = "http://localhost:5000/api/update"

def generate_simulated_payload(device_id):
    """Generates realistic fake data for simulated devices on the network."""
    return {
        "device_id": device_id,
        "hostname": f"{device_id}-Simulated",
        "os": "Ubuntu 22.04.3 LTS",
        "python_version": "3.12.0",
        "boot_time": "2024/01/01 08:00:00",
        "cpu": {
            "percent": round(random.uniform(10.0, 95.0), 1),
            "cores": random.choice([4, 8, 16]),
        },
        "ram": {
            "total": "16.00GB",
            "used": f"{round(random.uniform(4.0, 15.0), 2)}GB",
            "percent": round(random.uniform(30.0, 90.0), 1)
        },
        "disk": {
            "total": "512.00GB",
            "used": f"{round(random.uniform(100.0, 450.0), 2)}GB",
            "percent": round(random.uniform(40.0, 85.0), 1)
        },
        "battery": {
            "percent": random.randint(15, 100),
            "charging": random.choice([True, False])
        }
    }

def send_data(payload):
    """Sends the JSON payload to the central Flask server."""
    try:
        response = requests.post(SERVER_URL, json=payload, timeout=3)
        if response.status_code == 200:
            logging.info(f"Data pushed successfully for {payload['device_id']}")
        else:
            logging.warning(f"Failed push for {payload['device_id']}. Server returned: {response.status_code}")
    except requests.exceptions.RequestException:
        logging.error(f"API unreachable at {SERVER_URL}. Is app.py running? Retrying next cycle...")

def run_agent():
    logging.info(f"Starting System Monitor Agent. Updating every {Config.AGENT_UPDATE_INTERVAL} seconds.")
    
    while True:
        # 1. Process REAL machine (Laptop-01)
        try:
            real_metrics = SystemMonitor.get_all_metrics()
            real_payload = {
                "device_id": "Laptop-01",
                **real_metrics
            }
            send_data(real_payload)
        except Exception as e:
            logging.error(f"Error collecting hardware metrics: {e}")

        # 2. Process SIMULATED machines (Laptop-02, Laptop-03)
        sim_device_2 = generate_simulated_payload("Laptop-02")
        sim_device_3 = generate_simulated_payload("Laptop-03")
        
        send_data(sim_device_2)
        send_data(sim_device_3)

        # 3. Rest until the next tick
        time.sleep(Config.AGENT_UPDATE_INTERVAL)

if __name__ == "__main__":
    run_agent()