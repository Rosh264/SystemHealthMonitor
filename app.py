from flask import Flask, render_template, jsonify

from monitor import get_system_health
from logger import save_log, read_logs

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

CPU_THRESHOLD = 80


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/api/system-health")
def system_health():

    cpu, memory, disk = get_system_health()

    save_log(cpu, memory, disk)

    alert = ""

    if cpu >= CPU_THRESHOLD:

        alert = "🚨 High CPU Usage Detected!"

    return jsonify({

        "cpu": cpu,

        "memory": memory,

        "disk": disk,

        "alert": alert

    })


@app.route("/history")
def history():

    logs = read_logs()

    return render_template(

        "history.html",

        logs=logs

    )


if __name__ == "__main__":

    app.run(debug=True)