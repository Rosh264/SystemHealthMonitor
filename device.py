import json
import os

DEVICE_FILE = "data/devices.json"


def save_device(data):

    devices = {}

    if os.path.exists(DEVICE_FILE):

        with open(DEVICE_FILE, "r") as file:

            try:

                devices = json.load(file)

            except:

                devices = {}

    devices[data["device_id"]] = data

    with open(DEVICE_FILE, "w") as file:

        json.dump(devices, file, indent=4)


def get_devices():

    if not os.path.exists(DEVICE_FILE):

        return {}

    with open(DEVICE_FILE, "r") as file:

        try:

            return json.load(file)

        except:

            return {}