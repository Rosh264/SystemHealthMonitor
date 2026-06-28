import psutil
import platform
import socket


def get_system_health():

    return {

        "cpu": psutil.cpu_percent(),

        "memory": psutil.virtual_memory().percent,

        "disk": psutil.disk_usage("/").percent,

        "hostname": socket.gethostname(),

        "user": platform.node(),

        "os": platform.system() + " " + platform.release(),

        "python": platform.python_version(),

        "cpu_count": psutil.cpu_count(),

        "boot_time": psutil.boot_time()

    }