import psutil
import platform
import socket
import sys
from datetime import datetime

class SystemMonitor:
    @staticmethod
    def get_size(bytes_size, suffix="B"):
        """Scale bytes to its proper format (e.g., MB, GB)."""
        factor = 1024
        for unit in ["", "K", "M", "G", "T", "P"]:
            if bytes_size < factor:
                return f"{bytes_size:.2f}{unit}{suffix}"
            bytes_size /= factor
        return f"{bytes_size:.2f}Y{suffix}"

    @classmethod
    def get_all_metrics(cls):
        """Collects all system metrics in a dictionary."""
        # System Info
        uname = platform.uname()
        boot_time_timestamp = psutil.boot_time()
        bt = datetime.fromtimestamp(boot_time_timestamp)

        # CPU
        cpu_usage = psutil.cpu_percent(interval=0.1)
        
        # RAM
        svmem = psutil.virtual_memory()
        
        # Disk (Look for root partition, fallback to '/' if permissions fail)
        partitions = psutil.disk_partitions()
        disk_usage = None
        for partition in partitions:
            if partition.mountpoint == '/': 
                try:
                    disk_usage = psutil.disk_usage(partition.mountpoint)
                    break
                except PermissionError:
                    continue
        
        if not disk_usage:
            disk_usage = psutil.disk_usage('/') 

        # Battery (Handles desktops/WSL gracefully)
        battery = psutil.sensors_battery()
        battery_percent = battery.percent if battery else 100.0
        is_plugged = battery.power_plugged if battery else True

        return {
            "hostname": socket.gethostname(),
            "os": f"{uname.system} {uname.release}",
            "python_version": sys.version.split()[0],
            "boot_time": f"{bt.year}/{bt.month}/{bt.day} {bt.hour}:{bt.minute}:{bt.second}",
            
            "cpu": {
                "percent": cpu_usage,
                "cores": psutil.cpu_count(logical=True),
            },
            "ram": {
                "total": cls.get_size(svmem.total),
                "used": cls.get_size(svmem.used),
                "percent": svmem.percent
            },
            "disk": {
                "total": cls.get_size(disk_usage.total),
                "used": cls.get_size(disk_usage.used),
                "percent": disk_usage.percent
            },
            "battery": {
                "percent": battery_percent,
                "charging": is_plugged
            }
        }