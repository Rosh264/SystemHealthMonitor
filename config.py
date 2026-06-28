import os

class Config:
    # Base Directories
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    DATA_DIR = os.path.join(BASE_DIR, 'data')
    LOG_DIR = os.path.join(BASE_DIR, 'logs')

    # File Paths
    DEVICES_FILE = os.path.join(DATA_DIR, 'devices.json')
    ALERTS_FILE = os.path.join(DATA_DIR, 'alerts.json')
    HISTORY_FILE = os.path.join(LOG_DIR, 'system_health.json')

    # Application Limits & Settings
    MAX_HISTORY_LOGS = 1000
    OFFLINE_TIMEOUT_SECONDS = 15
    AGENT_UPDATE_INTERVAL = 5 # seconds