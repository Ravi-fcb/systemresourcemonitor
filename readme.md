# 💻 System Resource Monitor

A lightweight **real-time system resource monitoring web application** built with **Python, Flask, psutil, HTML, CSS, JavaScript, and Chart.js**.

The application continuously monitors important system resources such as **CPU usage, memory usage, disk I/O, and network activity** and displays the information through a live web dashboard. The collected metrics are also stored in a CSV file for later analysis or download.

---

## 🚀 Features

* 📊 **Real-time CPU Monitoring**

  * Displays current CPU utilization percentage.
  * Updates automatically every second.

* 🧠 **Memory Monitoring**

  * Tracks system memory utilization.
  * Displays memory usage as a percentage.

* 💾 **Disk I/O Monitoring**

  * Tracks disk read activity.
  * Tracks disk write activity.
  * Displays disk activity using live charts.

* 🌐 **Network Monitoring**

  * Tracks network bytes sent.
  * Tracks network bytes received.
  * Displays network activity in real time.

* 📈 **Interactive Dashboard**

  * Uses Chart.js for real-time graphical visualization.
  * Displays separate charts for CPU, memory, disk, and network activity.

* 📝 **CSV Logging**

  * System metrics are automatically stored in `logs/metrics.csv`.
  * Historical data can be downloaded directly from the dashboard.

* ⚡ **Automatic Data Collection**

  * A background Python thread collects system metrics every second.
  * The dashboard continuously requests the latest metrics through Flask API endpoints.

* 📱 **Responsive Interface**

  * Dashboard adjusts to different screen sizes.
  * Works on desktop and smaller screens.

---

## 🛠️ Technologies Used

### Backend

* **Python**
* **Flask** – Web framework and REST API
* **psutil** – System and process monitoring
* **CSV** – Persistent metric logging
* **Threading** – Background metric collection

### Frontend

* **HTML5**
* **CSS3**
* **JavaScript**
* **Chart.js** – Data visualization

---

## 🏗️ Project Architecture

```text
System Resource Monitor
│
├── app.py
│   ├── Flask Web Server
│   ├── System Metric Collection
│   ├── Background Thread
│   ├── REST API Endpoints
│   └── CSV Logging
│
├── templates/
│   └── index.html
│       └── Dashboard UI
│
├── static/
│   └── script.js
│       ├── Chart.js Configuration
│       ├── API Requests
│       └── Real-time Chart Updates
│
├── logs/
│   └── metrics.csv
│       └── Collected System Metrics
│
├── requirements.txt
└── README.md
```

---

## 🔄 How the System Works

The application follows a simple monitoring pipeline:

```text
Operating System
       │
       ▼
     psutil
       │
       ▼
Background Monitoring Thread
       │
       ├── CPU Usage
       ├── Memory Usage
       ├── Disk Read/Write
       └── Network Sent/Received
       │
       ├───────────────┐
       ▼               ▼
 In-Memory Data     CSV Log
       │               │
       ▼               ▼
 Flask API        metrics.csv
       │
       ▼
 JavaScript
       │
       ▼
 Chart.js Dashboard
```

### 1. Metric Collection

The `psutil` library is used to obtain system-level information.

The application collects:

* CPU utilization
* Memory utilization
* Disk read bytes
* Disk write bytes
* Network sent bytes
* Network received bytes

### 2. Background Thread

A separate daemon thread runs the `collect_metrics()` function.

The monitoring interval is:

```python
SAMPLE_INTERVAL = 1
```

Therefore, the application collects a new sample approximately every **1 second**.

### 3. Disk and Network Usage Calculation

`psutil` provides cumulative disk and network counters.

The application calculates activity between two samples:

```text
Current Counter - Previous Counter = Activity During Interval
```

For example:

```python
disk_read = disk.read_bytes - prev_disk.read_bytes
```

This gives the amount of data read during the sampling interval.

### 4. In-Memory Storage

The application keeps recent samples in the `samples` list.

```python
MAX_SAMPLES = 120
```

Only the most recent **120 samples** are retained in memory, representing approximately two minutes of data when sampling once per second.

### 5. CSV Logging

Every collected metric is also written to:

```text
logs/metrics.csv
```

The CSV contains:

```text
timestamp
cpu
memory
disk_read
disk_write
net_sent
net_recv
```

### 6. Flask API

The frontend communicates with the Flask backend using API endpoints.

The latest metric is available through:

```text
/api/latest
```

Historical in-memory metrics are available through:

```text
/api/history
```

The CSV log can be downloaded through:

```text
/download/log
```

### 7. Live Dashboard

The JavaScript frontend calls `/api/latest` every second.

The received data is added to the Chart.js graphs.

The dashboard keeps the latest **60 displayed points** to prevent the charts from becoming overcrowded.

---

## 📡 API Endpoints

| Endpoint        | Method | Description                             |
| --------------- | ------ | --------------------------------------- |
| `/`             | GET    | Displays the monitoring dashboard       |
| `/api/latest`   | GET    | Returns the latest system metrics       |
| `/api/history`  | GET    | Returns recent metrics stored in memory |
| `/download/log` | GET    | Downloads the CSV monitoring log        |

### Example `/api/latest` Response

```json
{
  "timestamp": "2026-08-16 14:30:25",
  "cpu": 12.5,
  "memory": 68.2,
  "disk_read": 524288,
  "disk_write": 131072,
  "net_sent": 2048,
  "net_recv": 4096
}
```

---

## 📊 Dashboard

The web dashboard contains four main charts:

### CPU Usage

Displays current CPU utilization as a percentage.

### Memory Usage

Displays the percentage of system memory currently being used.

### Disk Read/Write

Displays disk read and write activity in bytes per sampling interval.

### Network Sent/Received

Displays network traffic sent and received in bytes per sampling interval.

---

## 📁 Project Structure

```text
SystemResourceMonitor-main/
│
├── app.py
├── requirements.txt
├── README.md
│
├── logs/
│   └── metrics.csv
│
├── static/
│   └── script.js
│
└── templates/
    └── index.html
```

> The local `venv/` directory should not be uploaded to GitHub. A Python virtual environment can be recreated using the `requirements.txt` file.

---

## ⚙️ Installation

### Prerequisites

Make sure you have:

* Python 3.9 or higher
* pip
* Git
* A modern web browser

Check your Python installation:

```bash
python3 --version
```

Check pip:

```bash
pip3 --version
```

---

## 📥 Clone the Repository

```bash
git clone https://github.com/your-username/SystemResourceMonitor.git
```

Navigate into the project:

```bash
cd SystemResourceMonitor
```

---

## 🐍 Create a Virtual Environment

### macOS / Linux

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

---

## 📦 Install Dependencies

Install the required Python packages:

```bash
pip install -r requirements.txt
```

The project requires:

```text
Flask
psutil
```

---

## ▶️ Run the Application

Start the Flask application:

```bash
python app.py
```

You should see the Flask development server running on:

```text
http://127.0.0.1:5000
```

Open the URL in your browser:

```text
http://127.0.0.1:5000
```

You can also access the application from another device on the same network using the host machine's IP address because the application runs on:

```python
host="0.0.0.0"
```

---

## 📥 Download Monitoring Logs

The dashboard provides a **Download CSV Log** button.

Clicking it sends a request to:

```text
/download/log
```

and downloads:

```text
metrics.csv
```

The CSV file can then be opened using:

* Microsoft Excel
* Google Sheets
* Python pandas
* Any text editor
* Other data analysis tools

---

## 🧠 Important Python Concepts Used

This project demonstrates several useful Python concepts.

### Flask

Flask is used to create the web server and API endpoints.

```python
app = Flask(__name__)
```

### psutil

`psutil` provides access to system information.

```python
psutil.cpu_percent()
psutil.virtual_memory()
psutil.disk_io_counters()
psutil.net_io_counters()
```

### Multithreading

A background thread collects system metrics without blocking the Flask web server.

```python
threading.Thread(
    target=collect_metrics,
    daemon=True
)
```

### File Handling

Python file handling is used to store monitoring information in a CSV file.

```python
with open(LOG_FILE, "a", newline="") as f:
```

### JSON APIs

Flask converts Python dictionaries into JSON responses:

```python
return jsonify(samples[-1])
```

### Data Visualization

Chart.js is used to display the collected metrics as interactive line charts.

---

## 🔐 Notes

This project is intended primarily for **local system monitoring and learning purposes**.

The application reads system statistics from the machine on which the Flask server is running.

The project does not require a database because monitoring data is stored in:

```text
logs/metrics.csv
```

Recent data is additionally maintained in memory for real-time visualization.

---

## ⚠️ Limitations

* The application currently stores data in a CSV file instead of a database.
* Only recent samples are kept in memory.
* There is no user authentication.
* The dashboard does not provide alert notifications.
* The application is primarily designed for local monitoring.
* Disk and network values represent activity between sampling intervals rather than total disk/network usage.

---

## 🚀 Future Improvements

Possible improvements include:

* 🔔 CPU and memory threshold alerts
* 📧 Email notifications
* 🗄️ Database-based metric storage
* 👥 User authentication
* 📊 Longer historical graphs
* 📈 Performance analytics
* 🖥️ Process-level monitoring
* 💾 Disk space monitoring
* 🌐 Network bandwidth statistics
* 🌙 Dark mode
* 📱 Improved mobile UI
* 🐳 Docker support
* ☁️ Cloud deployment
* 📤 Export reports in CSV/PDF format

---

## 🎯 Use Cases

This project can be useful for:

* Learning system monitoring
* Understanding Python system libraries
* Learning Flask REST APIs
* Learning real-time frontend updates
* Visualizing system performance
* Monitoring resource usage during development
* Understanding background threads
* Practicing full-stack Python development

.

