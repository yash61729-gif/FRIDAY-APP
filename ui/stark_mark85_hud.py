import os
import sys
import json
import time
import math
import threading
import subprocess
import webview
from bottle import Bottle

hud_server = Bottle()

def generate_mark85_hud_html():
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>F.R.I.D.A.Y. Stark Mark LXXXV HUD Matrix</title>
        <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Share+Tech+Mono&display=swap" rel="stylesheet">
        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
                user-select: none;
            }
            body {
                background: #06090e radial-gradient(circle at center, #0b1526 0%, #030508 100%);
                color: #00f0ff;
                font-family: 'Share Tech Mono', monospace;
                height: 100vh;
                overflow: hidden;
                position: relative;
            }

            /* Tech Background Grid Lines */
            .bg-grid {
                position: absolute;
                top: 0; left: 0; width: 100%; height: 100%;
                background-image: 
                    linear-gradient(rgba(0, 240, 255, 0.05) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(0, 240, 255, 0.05) 1px, transparent 1px);
                background-size: 40px 40px;
                pointer-events: none;
            }

            /* Top Ribbon Navigation Tabs */
            #top-ribbon {
                position: absolute;
                top: 15px;
                left: 50%;
                transform: translateX(-50%);
                display: flex;
                gap: 8px;
                background: rgba(10, 18, 32, 0.85);
                padding: 6px 16px;
                border: 1px solid rgba(0, 240, 255, 0.4);
                border-radius: 4px;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.2);
                z-index: 10;
            }
            .ribbon-btn {
                background: linear-gradient(180deg, #102038 0%, #081222 100%);
                border: 1px solid #00f0ff;
                color: #00f0ff;
                padding: 4px 12px;
                font-size: 11px;
                font-family: 'Orbitron', sans-serif;
                cursor: pointer;
                transition: all 0.2s;
                display: flex;
                align-items: center;
                gap: 6px;
            }
            .ribbon-btn:hover {
                background: #00f0ff;
                color: #000;
                box-shadow: 0 0 10px #00f0ff;
            }

            /* Left Dock App Launcher */
            #left-dock {
                position: absolute;
                top: 80px;
                left: 20px;
                width: 170px;
                display: flex;
                flex-direction: column;
                gap: 8px;
                z-index: 10;
            }
            .dock-title {
                font-family: 'Orbitron', sans-serif;
                font-size: 11px;
                color: #ffd700;
                letter-spacing: 1px;
                margin-bottom: 4px;
                border-bottom: 1px solid #00f0ff;
                padding-bottom: 4px;
            }
            .dock-btn {
                background: linear-gradient(90deg, rgba(14, 28, 50, 0.9) 0%, rgba(6, 12, 24, 0.9) 100%);
                border: 1px solid rgba(0, 240, 255, 0.5);
                border-left: 4px solid #00f0ff;
                color: #ffffff;
                padding: 8px 12px;
                font-size: 12px;
                cursor: pointer;
                transition: all 0.2s;
                display: flex;
                align-items: center;
                gap: 8px;
            }
            .dock-btn:hover {
                background: rgba(0, 240, 255, 0.25);
                border-color: #00f0ff;
                box-shadow: 0 0 12px rgba(0, 240, 255, 0.4);
                transform: translateX(4px);
            }

            /* Center Arc Reactor Ring Hologram */
            #arc-container {
                position: absolute;
                top: 50%;
                left: 50%;
                transform: translate(-50%, -55%);
                width: 380px;
                height: 380px;
                display: flex;
                justify-content: center;
                align-items: center;
                z-index: 5;
            }
            .ring {
                position: absolute;
                border-radius: 50%;
                border: 2px dashed rgba(0, 240, 255, 0.6);
                animation: spin 20s linear infinite;
            }
            .ring-1 { width: 360px; height: 360px; border-style: solid; border-width: 1px; border-color: rgba(0, 240, 255, 0.3); }
            .ring-2 { width: 300px; height: 300px; border-width: 3px; border-color: #00f0ff transparent #00f0ff transparent; animation-duration: 12s; }
            .ring-3 { width: 220px; height: 220px; border-width: 2px; border-style: dotted; border-color: #ffd700; animation-direction: reverse; animation-duration: 8s; }
            .core-btn {
                width: 140px;
                height: 140px;
                border-radius: 50%;
                background: radial-gradient(circle, #00f0ff 0%, #062038 70%, #000 100%);
                border: 3px solid #00f0ff;
                box-shadow: 0 0 35px #00f0ff, inset 0 0 20px #00f0ff;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                color: #ffffff;
                font-family: 'Orbitron', sans-serif;
                font-weight: 900;
                font-size: 15px;
                letter-spacing: 2px;
                cursor: pointer;
                z-index: 10;
                animation: pulse 2s ease-in-out infinite alternate;
            }
            @keyframes spin { 100% { transform: rotate(360deg); } }
            @keyframes pulse { 0% { box-shadow: 0 0 25px #00f0ff; } 100% { box-shadow: 0 0 50px #00f0ff, 0 0 80px #00f0ff; } }

            /* Right Top Digital Clock & Network Telemetry */
            #right-top-telemetry {
                position: absolute;
                top: 25px;
                right: 25px;
                width: 240px;
                background: rgba(8, 16, 30, 0.85);
                border: 1px solid #00f0ff;
                border-radius: 6px;
                padding: 12px 16px;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.2);
                z-index: 10;
            }
            .clock-display {
                font-family: 'Orbitron', sans-serif;
                font-size: 26px;
                font-weight: 800;
                color: #ffffff;
                text-shadow: 0 0 10px #00f0ff;
                text-align: right;
            }
            .clock-ampm { font-size: 12px; color: #ffd700; }
            .net-stat {
                font-size: 11px;
                color: #8aa4c8;
                margin-top: 6px;
                display: flex;
                justify-content: space-between;
                border-top: 1px solid rgba(0, 240, 255, 0.2);
                padding-top: 4px;
            }

            /* Right Bottom Sticky Notes & Session Panel */
            #right-bottom-notes {
                position: absolute;
                bottom: 50px;
                right: 25px;
                width: 280px;
                height: 260px;
                background: rgba(6, 14, 26, 0.9);
                border: 1px solid #00f0ff;
                border-radius: 6px;
                padding: 12px;
                box-shadow: 0 0 20px rgba(0, 240, 255, 0.25);
                display: flex;
                flex-direction: column;
                z-index: 10;
            }
            .notes-hdr {
                font-family: 'Orbitron', sans-serif;
                font-size: 11px;
                color: #00ffcc;
                border-bottom: 1px solid #00f0ff;
                padding-bottom: 6px;
                margin-bottom: 8px;
            }
            .notes-content {
                flex: 1;
                font-size: 11px;
                color: #00f0ff;
                line-height: 1.6;
                overflow-y: auto;
            }

            /* Bottom Center 3D Power Gauge & Quote Bar */
            #bottom-bar {
                position: absolute;
                bottom: 12px;
                left: 50%;
                transform: translateX(-50%);
                font-size: 11px;
                color: #8aa4c8;
                letter-spacing: 1px;
                z-index: 10;
            }
            .quote { color: #ffd700; font-style: italic; }

            /* 3D Power Cylinder Indicator */
            #power-cylinder {
                position: absolute;
                bottom: 45px;
                left: 320px;
                width: 140px;
                height: 100px;
                display: flex;
                flex-direction: column;
                align-items: center;
                z-index: 10;
            }
            .cyl-glass {
                width: 60px;
                height: 70px;
                border: 2px solid #00f0ff;
                border-radius: 10px;
                background: rgba(0, 240, 255, 0.05);
                position: relative;
                overflow: hidden;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.3);
            }
            .cyl-fill {
                position: absolute;
                bottom: 0; left: 0; width: 100%; height: 75%;
                background: linear-gradient(180deg, #00f0ff 0%, #063852 100%);
                box-shadow: 0 0 10px #00f0ff;
            }
            .cyl-label { font-size: 10px; color: #ffd700; margin-top: 4px; font-family: 'Orbitron', sans-serif; }
        </style>
    </head>
    <body>
        <div class="bg-grid"></div>

        <!-- Top Ribbon Navigation Tabs -->
        <div id="top-ribbon">
            <div class="ribbon-btn">💻 TERMINAL</div>
            <div class="ribbon-btn">🐍 PYCHARM</div>
            <div class="ribbon-btn">⚡ VS CODE</div>
            <div class="ribbon-btn">🌐 CHROME</div>
            <div class="ribbon-btn">🎵 SPOTIFY</div>
            <div class="ribbon-btn">📁 FINDER</div>
        </div>

        <!-- Left Dock App Launcher Panel -->
        <div id="left-dock">
            <div class="dock-title">✦ STARK DOCK</div>
            <div class="dock-btn">💻 My Mac PC</div>
            <div class="dock-btn">🌐 Chrome Browser</div>
            <div class="dock-btn">📊 Task Manager</div>
            <div class="dock-btn">⚡ Command Terminal</div>
            <div class="dock-btn">🛠️ VS Code Studio</div>
            <div class="dock-btn">📝 Notes Vault</div>
            <div class="dock-btn">🎧 Spotify Beats</div>
        </div>

        <!-- Center Arc Reactor Hologram -->
        <div id="arc-container">
            <div class="ring ring-1"></div>
            <div class="ring ring-2"></div>
            <div class="ring ring-3"></div>
            <div class="core-btn">
                <span>F.R.I.D.A.Y.</span>
                <span style="font-size:9px; color:#ffd700; margin-top:4px;">MARK LXXXV</span>
            </div>
        </div>

        <!-- 3D Power Cylinder Battery -->
        <div id="power-cylinder">
            <div class="cyl-glass">
                <div class="cyl-fill"></div>
            </div>
            <div class="cyl-label">POWER: 100% NOMINAL</div>
        </div>

        <!-- Right Top Digital Clock & Telemetry -->
        <div id="right-top-telemetry">
            <div class="clock-display" id="clock">12:44 <span class="clock-ampm">PM</span></div>
            <div class="net-stat"><span>NETWORK:</span> <strong style="color:#00ffcc;">ONLINE</strong></div>
            <div class="net-stat"><span>IP ADDR:</span> <strong>127.0.0.1 (LOCAL)</strong></div>
            <div class="net-stat"><span>SPEED:</span> <strong>1.2 GB/s</strong></div>
        </div>

        <!-- Right Bottom Interactive Holographic Sticky Notes -->
        <div id="right-bottom-notes">
            <div class="notes-hdr">📌 STARK SESSION PROJECT NOTES</div>
            <div class="notes-content">
                * Mark LXXXV HUD Matrix (ACTIVE)<br>
                * Multi-Model Intelligence Router (ONLINE)<br>
                * FastMCP Server Integration (STABLE)<br>
                * F.R.I.D.A.Y. HD Female Engine (READY)<br>
                * Real-World News Telecast (CONNECTED)<br>
                -------------------------------------<br>
                Status: All Mark 85 systems nominal, Boss!
            </div>
        </div>

        <!-- Bottom Quote Bar -->
        <div id="bottom-bar">
            "Only two things are infinite, the universe and human stupidity - Einstein" &nbsp;|&nbsp; <span class="quote">F.R.I.D.A.Y. SYSTEM OPERATIONAL</span>
        </div>

        <script>
            function updateClock() {
                const now = new Date();
                let hours = now.getHours();
                let minutes = now.getMinutes();
                let ampm = hours >= 12 ? 'PM' : 'AM';
                hours = hours % 12;
                hours = hours ? hours : 12;
                minutes = minutes < 10 ? '0' + minutes : minutes;
                document.getElementById('clock').innerHTML = hours + ':' + minutes + ' <span class="clock-ampm">' + ampm + '</span>';
            }
            setInterval(updateClock, 1000);
            updateClock();
        </script>
    </body>
    </html>
    """
    return html

@hud_server.route('/')
def serve_hud():
    return generate_mark85_hud_html()

def run_hud_server():
    try:
        hud_server.run(host='127.0.0.1', port=5501, quiet=True)
    except Exception as e:
        print(f"[HUD Server Warning] {e}")

class StarkMark85HUDWindow:
    """
    Stark Mark LXXXV Desktop HUD Interface Application (Exact Match to Reference Design).
    Served via Bottle Local HTTP Server (http://127.0.0.1:5501).
    Opens 100% instantly on macOS!
    """
    def __init__(self):
        pass

    def run(self):
        server_thread = threading.Thread(target=run_hud_server, daemon=True)
        server_thread.start()
        time.sleep(0.3)

        window = webview.create_window(
            title='F.R.I.D.A.Y. Stark Mark LXXXV Desktop HUD Interface',
            url='http://127.0.0.1:5501/',
            width=1280,
            height=720,
            resizable=True,
            on_top=True
        )
        webview.start()

if __name__ == "__main__":
    app = StarkMark85HUDWindow()
    app.run()
