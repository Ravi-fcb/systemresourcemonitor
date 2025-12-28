"""
System Resource Monitor Web App
--------------------------------
Tracks CPU, Memory, Disk I/O, and Network usage in real time,
logs data to CSV, and provides a live dashboard via Flask.
"""

from flask import Flask, render_template, jsonify, send_file
import psutil
import csv
import os
import threading
import time
from datetime import datetime

app = Flask(__name__)
LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "metrics.csv")
SAMPLE_INTERVAL = 1  # seconds
MAX_SAMPLES = 120  # keep last 2 minutes of data in memory
samples = []

os.makedirs(LOG_DIR, exist_ok=True)

# Initialize log file
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "cpu", "memory", "disk_read", "disk_write", "net_sent", "net_recv"])


def collect_metrics():
    """Background thread that collects system metrics every SAMPLE_INTERVAL seconds."""
    prev_disk = psutil.disk_io_counters()
    prev_net = psutil.net_io_counters()

    while True:
        cpu = psutil.cpu_percent(interval=None)
        mem = psutil.virtual_memory().percent
        disk = psutil.disk_io_counters()
        net = psutil.net_io_counters()

        disk_read = disk.read_bytes - prev_disk.read_bytes
        disk_write = disk.write_bytes - prev_disk.write_bytes
        net_sent = net.bytes_sent - prev_net.bytes_sent
        net_recv = net.bytes_recv - prev_net.bytes_recv

        prev_disk, prev_net = disk, net

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        sample = {
            "timestamp": timestamp,
            "cpu": cpu,
            "memory": mem,
            "disk_read": disk_read,
            "disk_write": disk_write,
            "net_sent": net_sent,
            "net_recv": net_recv
        }

        # Save in memory
        samples.append(sample)
        if len(samples) > MAX_SAMPLES:
            samples.pop(0)

        # Log to CSV
        with open(LOG_FILE, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, cpu, mem, disk_read, disk_write, net_sent, net_recv])

        time.sleep(SAMPLE_INTERVAL)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/latest")
def api_latest():
    if not samples:
        return jsonify({"error": "no data yet"}), 204
    return jsonify(samples[-1])


@app.route("/api/history")
def api_history():
    return jsonify(samples)


@app.route("/download/log")
def download_log():
    if not os.path.exists(LOG_FILE):
        return jsonify({"error": "log not found"}), 404
    return send_file(LOG_FILE, as_attachment=True)


def start_background_thread():
    t = threading.Thread(target=collect_metrics, daemon=True)
    t.start()


if __name__ == "__main__":
    start_background_thread()
    app.run(host="0.0.0.0", port=5000, debug=True)
