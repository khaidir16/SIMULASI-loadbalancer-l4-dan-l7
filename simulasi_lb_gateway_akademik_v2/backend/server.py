from flask import Flask, jsonify, request
from datetime import datetime
import os
import socket
import time
import random

app = Flask(__name__)

NODE_NAME = os.getenv("NODE_NAME", "academic-node")
NODE_ID = os.getenv("NODE_ID", socket.gethostname())
CLUSTER_LABEL = os.getenv("CLUSTER_LABEL", "I4")
SERVICE_ROLE = os.getenv("SERVICE_ROLE", "Academic API")
THEME_COLOR = os.getenv("THEME_COLOR", "#38bdf8")
WORK_DELAY = float(os.getenv("WORK_DELAY", "0.12"))
JITTER = float(os.getenv("JITTER", "0.03"))

REQUEST_COUNTER = 0


def simulate_processing() -> float:
    delay = WORK_DELAY + random.uniform(0, JITTER)
    time.sleep(delay)
    return round(delay, 3)


@app.route("/")
def index():
    global REQUEST_COUNTER
    REQUEST_COUNTER += 1
    delay_used = simulate_processing()
    host = socket.gethostname()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""
<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Academic Gateway Node</title>
    <style>
        body {{
            margin: 0;
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            background: linear-gradient(135deg, #0f172a, #1e293b, #111827);
            font-family: Arial, Helvetica, sans-serif;
            color: #e5e7eb;
        }}
        .panel {{
            width: 520px;
            border-radius: 24px;
            background: rgba(15, 23, 42, 0.94);
            border: 1px solid rgba(148, 163, 184, 0.25);
            box-shadow: 0 24px 60px rgba(0, 0, 0, 0.45);
            padding: 32px;
        }}
        .badge {{
            display: inline-block;
            padding: 8px 14px;
            border-radius: 999px;
            background: rgba(255, 255, 255, 0.07);
            color: {THEME_COLOR};
            font-weight: bold;
            letter-spacing: 0.5px;
        }}
        h1 {{
            margin: 20px 0 6px;
            font-size: 30px;
            color: #ffffff;
        }}
        .subtitle {{
            color: #94a3b8;
            margin-bottom: 24px;
        }}
        .grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 14px;
        }}
        .box {{
            padding: 16px;
            border-radius: 16px;
            background: #020617;
            border-top: 4px solid {THEME_COLOR};
        }}
        .label {{
            font-size: 12px;
            color: #94a3b8;
            text-transform: uppercase;
            margin-bottom: 8px;
        }}
        .value {{
            font-size: 18px;
            font-weight: bold;
            color: {THEME_COLOR};
            word-break: break-word;
        }}
        .footer {{
            margin-top: 24px;
            padding: 14px;
            border-radius: 14px;
            background: rgba(255, 255, 255, 0.05);
            color: #cbd5e1;
            font-size: 13px;
            line-height: 1.5;
        }}
    </style>
</head>
<body>
    <div class="panel">
        <div class="badge">{CLUSTER_LABEL} CLUSTER</div>
        <h1>Academic Service Gateway</h1>
        <div class="subtitle">Simulasi load balancing untuk layanan akademik kampus</div>
        <div class="grid">
            <div class="box">
                <div class="label">Node aktif</div>
                <div class="value">{NODE_NAME}</div>
            </div>
            <div class="box">
                <div class="label">Peran layanan</div>
                <div class="value">{SERVICE_ROLE}</div>
            </div>
            <div class="box">
                <div class="label">Hostname</div>
                <div class="value">{host}</div>
            </div>
            <div class="box">
                <div class="label">Delay proses</div>
                <div class="value">{delay_used} detik</div>
            </div>
        </div>
        <div class="footer">
            Request ke-{REQUEST_COUNTER} diproses pada {now}.<br>
            Refresh halaman untuk melihat perpindahan request antar node.
        </div>
    </div>
</body>
</html>
"""


@app.route("/api/status")
def status():
    global REQUEST_COUNTER
    REQUEST_COUNTER += 1
    delay_used = simulate_processing()
    return jsonify({
        "cluster": CLUSTER_LABEL,
        "node_name": NODE_NAME,
        "node_id": NODE_ID,
        "service_role": SERVICE_ROLE,
        "hostname": socket.gethostname(),
        "request_number": REQUEST_COUNTER,
        "processing_delay_seconds": delay_used,
        "client_ip": request.headers.get("X-Real-IP", request.remote_addr),
        "timestamp": datetime.now().isoformat(timespec="seconds")
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
