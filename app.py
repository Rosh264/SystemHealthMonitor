from flask import Flask, render_template, jsonify

from monitor import get_system_health
from logger import save_log, read_logs
from config import CPU_THRESHOLD

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/system-health")
def system_health():

    system = get_system_health()

    save_log(
        system["cpu"],
        system["memory"],
        system["disk"]
    )

    alert = ""

    if system["cpu"] >= CPU_THRESHOLD:
        alert = "🚨 High CPU Usage Detected!"

    system["alert"] = alert

    return jsonify(system)


@app.route("/history")
def history():

    logs = read_logs()

    # Show latest records first
    logs.reverse()

    return render_template(
        "history.html",
        logs=logs
    )


if __name__ == "__main__":
    app.run(debug=True)