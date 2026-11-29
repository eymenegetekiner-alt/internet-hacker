
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Network Control")

devices = [
    {
        "id": 1,
        "name": "Windows PC",
        "ip": "192.168.1.10",
        "mac": "AA:BB:CC:DD:EE:01",
        "status": "Connected"
    },
    {
        "id": 2,
        "name": "Android Phone",
        "ip": "192.168.1.11",
        "mac": "AA:BB:CC:DD:EE:02",
        "status": "Connected"
    },
    {
        "id": 3,
        "name": "Laptop",
        "ip": "192.168.1.12",
        "mac": "AA:BB:CC:DD:EE:03",
        "status": "Connected"
    }
]

@app.get("/", response_class=HTMLResponse)
async def home():
    html = """
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Network Control</title>
        <style>
            body {
                background: #090e19;
                color: white;
                font-family: Arial;
                padding: 25px;
            }
            h1 { color: #38bdf8; }
            .device {
                background: #151f32;
                padding: 18px;
                border-radius: 12px;
                margin: 12px 0;
            }
            button {
                background: #0284c7;
                color: white;
                border: none;
                padding: 12px 20px;
                border-radius: 8px;
                cursor: pointer;
                margin: 5px;
            }
            .danger { background: #dc2626; }
            .status { color: #4ade80; }
        </style>
    </head>
    <body>
        <h1>🌐 Network Control</h1>
        <p>Wi-Fi Network Management Dashboard</p>

        <h2>Connected Devices</h2>
        <div id="devices">Loading...</div>

        <h2>Network Actions</h2>
        <button onclick="alert('Router API bağlantısı gerekli')">
            Disconnect All
        </button>
        <button onclick="alert('Router API bağlantısı gerekli')">
            Connect All
        </button>

        <script>
            async function loadDevices() {
                const response = await fetch('/api/devices');
                const devices = await response.json();

                document.getElementById('devices').innerHTML =
                    devices.map(device => `
                        <div class="device">
                            <h3>${device.name}</h3>
                            <p>IP: ${device.ip}</p>
                            <p>MAC: ${device.mac}</p>
                            <p class="status">${device.status}</p>
                            <button onclick="alert('Router API bağlantısı gerekli')">
                                Disconnect
                            </button>
                            <button onclick="alert('Router API bağlantısı gerekli')">
                                Connect
                            </button>
                        </div>
                    `).join('');
            }

            loadDevices();
        </script>
    </body>
    </html>
    """
    return html


@app.get("/api/devices")
async def get_devices():
    return devices


@app.get("/api/status")
async def get_status():
    return {
        "network": "Wi-Fi",
        "connected_devices": len(devices),
        "status": "Online"
    }
