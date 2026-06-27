# pyrefly: ignore [missing-import]
from flask import Flask, render_template
from datetime import datetime
import psutil

app = Flask(__name__)


@app.route("/")
def home(current_time = datetime.now().strftime("%H:%M:%S")):

    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage("C:\\").percent

    return render_template(
    "index.html",
    cpu=cpu,
    memory=memory,
    disk=disk,
    time=current_time
    )


if __name__ == "__main__":
    app.run(debug=True)