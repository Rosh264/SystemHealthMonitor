from flask import Flask, render_template, jsonify
import psutil

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/system-health")
def system_health():
    data = {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)