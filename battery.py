import psutil


def get_battery_info():

    battery = psutil.sensors_battery()

    info = {

        "battery": None,

        "charging": "Unknown",

        "temperature": "Not Supported"

    }

    if battery:

        info["battery"] = round(battery.percent, 1)

        if battery.power_plugged:
            info["charging"] = "Charging"
        else:
            info["charging"] = "Discharging"

    try:

        temps = psutil.sensors_temperatures()

        if temps:

            first_sensor = list(temps.values())[0]

            if first_sensor:

                info["temperature"] = round(first_sensor[0].current, 1)

    except:

        pass

    return info