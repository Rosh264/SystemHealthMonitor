import psutil
import json
import os
import time
from datetime import datetime

def get_system_data():
    return {
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("C:\\").percent
    }

def save_data(data):
    with open("logs/system_health.json", "w") as file:
        json.dump(data, file, indent=4)

def display_data(data):
    os.system("cls")

    print("===== System Health Monitor =====")
    print(f"Time   : {data['time']}")
    print(f"CPU    : {data['cpu']}%")
    print(f"Memory : {data['memory']}%")
    print(f"Disk   : {data['disk']}%")

def main():
    while True:
        data = get_system_data()
        save_data(data)
        display_data(data)
        time.sleep(2)

main()