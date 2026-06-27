import json
import os

from datetime import datetime

from config import LOG_FILE


def save_log(cpu, memory, disk):

    log = {

        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),

        "cpu": cpu,

        "memory": memory,

        "disk": disk

    }

    logs=[]

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE,"r") as file:

            try:

                logs=json.load(file)

            except:

                logs=[]

    logs.append(log)

    with open(LOG_FILE,"w") as file:

        json.dump(logs,file,indent=4)


def read_logs():

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE,"r") as file:

            try:

                return json.load(file)

            except:

                return []

    return []