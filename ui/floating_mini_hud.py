import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import time
import threading
import subprocess
import webview
from bottle import Bottle, response

server_app = Bottle()

@server_app.route('/close_widget')
def close_widget():
    """Route to terminate floating HUD process."""
    def _shutdown():
        time.sleep(0.1)
        os._exit(0)
    threading.Thread(target=_shutdown, daemon=True).start()
    return "DISENGAGED"

@server_app.route('/')
def serve_mini_hud():
    response.headers['Access-Control-Allow-Origin'] = '*'
    html = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>F.R.I.D.A.Y. Holographic Arc Reactor HUD</title>
        <link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;900&family=Orbitron:wght@600;800&display=swap" rel="stylesheet">
        <style>
            * {
                box-sizing: border-box;
                margin: 0;
                padding: 0;
                user-select: none;
            }
            body {
                background: radial-gradient(circle at center, #091a2e 0%, #030a14 70%, #01040a 100%);
                height: 100vh;
                width: 100vw;
                display: flex;
                justify-content: center;
                align-items: center;
                overflow: hidden;
                font-family: 'Cinzel', serif;
                -webkit-app-region: drag; /* Draggable frameless window */
                position: relative;
            }

            /* Glowing Close X Button */
            .close-btn {
                position: absolute;
                top: 10px;
                right: 14px;
                background: rgba(255, 0, 85, 0.2);
                border: 1px solid #ff0055;
                color: #ff0055;
                font-family: 'Orbitron', sans-serif;
                font-size: 11px;
                font-weight: bold;
                padding: 4px 8px;
                border-radius: 4px;
                cursor: pointer;
                z-index: 100;
                -webkit-app-region: no-drag;
                transition: all 0.2s;
            }
            .close-btn:hover {
                background: #ff0055;
                color: #ffffff;
                box-shadow: 0 0 10px #ff0055;
            }

            /* Container for Holographic Arc Reactor */
            .hud-container {
                position: relative;
                width: 300px;
                height: 300px;
                display: flex;
                justify-content: center;
                align-items: center;
                cursor: pointer;
            }

            /* Outer Ring 1 - Counter Clockwise Slow */
            .ring-outer {
                position: absolute;
                width: 280px;
                height: 280px;
                border-radius: 50%;
                border: 2px dashed rgba(0, 240, 255, 0.4);
                border-top: 4px solid #00f0ff;
                border-bottom: 4px solid #00f0ff;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.3);
                animation: spinCounter 12s linear infinite;
            }

            /* Middle Ring 2 - Clockwise Fast */
            .ring-middle {
                position: absolute;
                width: 230px;
                height: 230px;
                border-radius: 50%;
                border: 2px solid rgba(0, 240, 255, 0.2);
                border-left: 5px solid #00f0ff;
                border-right: 5px solid #00ffcc;
                filter: drop-shadow(0 0 8px #00f0ff);
                animation: spinClockwise 8s linear infinite;
            }

            /* Tick Marks Ring 3 */
            .ring-ticks {
                position: absolute;
                width: 190px;
                height: 190px;
                border-radius: 50%;
                border: 3px dotted rgba(0, 240, 255, 0.6);
                animation: spinCounter 15s linear infinite;
            }

            /* Inner Glow Ring 4 */
            .ring-inner {
                position: absolute;
                width: 140px;
                height: 140px;
                border-radius: 50%;
                border: 3px solid #00f0ff;
                box-shadow: inset 0 0 15px #00f0ff, 0 0 20px #00f0ff;
                animation: pulseGlow 2s ease-in-out infinite alternate;
            }

            /* Center Core Text */
            .core-text {
                position: absolute;
                font-family: 'Cinzel', serif;
                font-size: 16px;
                font-weight: 700;
                color: #ffffff;
                letter-spacing: 3px;
                text-shadow: 0 0 10px #00f0ff, 0 0 20px #00f0ff;
                z-index: 10;
                -webkit-app-region: no-drag;
            }

            /* Subtitle Telemetry */
            .status-text {
                position: absolute;
                bottom: 20px;
                font-family: 'Orbitron', sans-serif;
                font-size: 9px;
                color: #00ffcc;
                letter-spacing: 2px;
                text-transform: uppercase;
                text-shadow: 0 0 8px #00ffcc;
            }

            /* Keyframe Animations */
            @keyframes spinClockwise {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }

            @keyframes spinCounter {
                0% { transform: rotate(360deg); }
                100% { transform: rotate(0deg); }
            }

            @keyframes pulseGlow {
                0% { box-shadow: inset 0 0 10px #00f0ff, 0 0 15px #00f0ff; opacity: 0.8; }
                100% { box-shadow: inset 0 0 25px #00f0ff, 0 0 35px #00f0ff; opacity: 1; }
            }
        </style>
    </head>
    <body>
        <div class="close-btn" onclick="closeWidget(event)">✕ CLOSE</div>

        <div class="hud-container" onclick="openDashboard()">
            <div class="ring-outer"></div>
            <div class="ring-middle"></div>
            <div class="ring-ticks"></div>
            <div class="ring-inner"></div>
            <div class="core-text">F.R.I.D.A.Y.</div>
            <div class="status-text">● ONLINE</div>
        </div>

        <script>
            function openDashboard() {
                window.location.href = 'http://127.0.0.1:5500/';
            }

            function closeWidget(e) {
                if (e) e.stopPropagation();
                fetch('/close_widget').then(() => {
                    window.close();
                });
            }
        </script>
    </body>
    </html>
    """
    return html

def run_bottle_server():
    try:
        server_app.run(host='127.0.0.1', port=5502, quiet=True)
    except Exception as e:
        print(f"[Bottle Server Warning] {e}")

class SmallFloatingStarkHUD:
    """
    Floating Holographic Arc Reactor HUD Window.
    With glowing [✕ CLOSE] button to close/disengage the window anytime!
    Draggable, frameless, floating window with spinning cyan arc reactor rings.
    """
    def __init__(self, close_terminal: bool = True):
        self.close_terminal = close_terminal

    def run(self):
        server_thread = threading.Thread(target=run_bottle_server, daemon=True)
        server_thread.start()
        import time
        time.sleep(0.3)

        window = webview.create_window(
            title='F.R.I.D.A.Y. Holographic Arc Reactor Core',
            url='http://127.0.0.1:5502/',
            width=340,
            height=340,
            frameless=True,
            easy_drag=True,
            on_top=True,
            transparent=True
        )
        webview.start(http_server=True)

if __name__ == "__main__":
    app = SmallFloatingStarkHUD(close_terminal=False)
    app.run()
