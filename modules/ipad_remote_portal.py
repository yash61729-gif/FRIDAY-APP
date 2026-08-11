import socket
import threading
import config
from flask import Flask, render_template_string, request, jsonify

class iPadRemotePortalEngine:
    """
    Stark Mark LXXXV iPad Remote Web Access Portal.
    Allows accessing F.R.I.D.A.Y. from iPad 5th Gen over Wi-Fi!
    """
    def __init__(self, jarvis_instance=None):
        self.jarvis = jarvis_instance
        self.app = Flask(__name__)
        self.port = 5000
        self.server_thread = None
        self._setup_routes()

    def get_local_ip(self) -> str:
        """Discovers Mac's local network IP address."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except Exception:
            return "127.0.0.1"

    def _setup_routes(self):
        HTML_TEMPLATE = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
            <title>F.R.I.D.A.Y. Mark LXXXV iPad Portal</title>
            <style>
                body {
                    background: #050b14;
                    color: #00f0ff;
                    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
                    margin: 0;
                    padding: 20px;
                    display: flex;
                    flex-direction: column;
                    align-items: center;
                    min-height: 100vh;
                    box-sizing: border-box;
                }
                .hud-card {
                    background: rgba(10, 25, 45, 0.85);
                    border: 1.5px solid #00f0ff;
                    box-shadow: 0 0 25px rgba(0, 240, 255, 0.35);
                    border-radius: 16px;
                    padding: 24px;
                    width: 100%;
                    max-width: 650px;
                    margin-bottom: 20px;
                    backdrop-filter: blur(10px);
                }
                h1 {
                    color: #ffd700;
                    text-align: center;
                    margin-top: 0;
                    font-size: 24px;
                    letter-spacing: 2px;
                    text-shadow: 0 0 10px rgba(255, 215, 0, 0.5);
                }
                .arc-circle {
                    width: 140px;
                    height: 140px;
                    border: 3px dashed #00f0ff;
                    border-radius: 50%;
                    margin: 15px auto;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    animation: spin 12s linear infinite;
                    box-shadow: inset 0 0 20px rgba(0, 240, 255, 0.5);
                }
                @keyframes spin {
                    from { transform: rotate(0deg); }
                    to { transform: rotate(360deg); }
                }
                .arc-inner {
                    width: 90px;
                    height: 90px;
                    border: 2px solid #ffd700;
                    border-radius: 50%;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    color: #00f0ff;
                    font-weight: bold;
                    font-size: 13px;
                }
                .chat-box {
                    height: 250px;
                    overflow-y: auto;
                    border: 1px solid rgba(0, 240, 255, 0.3);
                    border-radius: 10px;
                    padding: 12px;
                    background: rgba(0, 0, 0, 0.4);
                    margin-bottom: 15px;
                }
                .msg {
                    margin-bottom: 10px;
                    padding: 8px 12px;
                    border-radius: 8px;
                    line-height: 1.4;
                }
                .msg.user {
                    background: rgba(255, 215, 0, 0.15);
                    border-left: 3px solid #ffd700;
                    color: #fff;
                }
                .msg.friday {
                    background: rgba(0, 240, 255, 0.15);
                    border-left: 3px solid #00f0ff;
                    color: #00f0ff;
                }
                .input-group {
                    display: flex;
                    gap: 10px;
                }
                input[type="text"] {
                    flex: 1;
                    padding: 14px;
                    border-radius: 10px;
                    border: 1px solid #00f0ff;
                    background: #091526;
                    color: #fff;
                    font-size: 16px;
                    outline: none;
                }
                button {
                    padding: 14px 22px;
                    background: linear-gradient(135deg, #00f0ff, #0088ff);
                    border: none;
                    border-radius: 10px;
                    color: #000;
                    font-weight: bold;
                    font-size: 16px;
                    cursor: pointer;
                    box-shadow: 0 0 15px rgba(0, 240, 255, 0.4);
                }
                .btn-mic {
                    background: linear-gradient(135deg, #ffd700, #ff8800);
                }
            </style>
        </head>
        <body>
            <div class="hud-card">
                <h1>F.R.I.D.A.Y. MARK LXXXV</h1>
                <div class="arc-circle">
                    <div class="arc-inner">ONLINE</div>
                </div>
                <div class="chat-box" id="chatBox">
                    <div class="msg friday">F.R.I.D.A.Y.: iPad Remote Portal Active, Boss. Systems Online.</div>
                </div>
                <div class="input-group">
                    <input type="text" id="userInput" placeholder="Type directive or speak..." onkeydown="if(event.key==='Enter') sendCmd()">
                    <button onclick="sendCmd()">SEND</button>
                    <button class="btn-mic" onclick="speakCmd()">🎙️ MIC</button>
                </div>
            </div>

            <script>
                function sendCmd() {
                    const inp = document.getElementById('userInput');
                    const text = inp.value.trim();
                    if (!text) return;

                    addMsg(text, 'user');
                    inp.value = '';

                    fetch('/api/command', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({command: text})
                    })
                    .then(r => r.json())
                    .then(d => {
                        addMsg(d.response, 'friday');
                    })
                    .catch(e => {
                        addMsg('System error: ' + e, 'friday');
                    });
                }

                function addMsg(text, sender) {
                    const box = document.getElementById('chatBox');
                    const div = document.createElement('div');
                    div.className = 'msg ' + sender;
                    div.innerText = (sender === 'user' ? 'Boss: ' : 'F.R.I.D.A.Y.: ') + text;
                    box.appendChild(div);
                    box.scrollTop = box.scrollHeight;
                }

                function speakCmd() {
                    if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
                        alert('Voice recognition not supported in this browser. Please type.');
                        return;
                    }
                    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
                    const rec = new SpeechRecognition();
                    rec.lang = 'en-US';
                    rec.start();
                    addMsg('Listening via iPad Mic...', 'friday');
                    rec.onresult = function(e) {
                        const transcript = e.results[0][0].transcript;
                        document.getElementById('userInput').value = transcript;
                        sendCmd();
                    };
                }
            </script>
        </body>
        </html>
        """

        @self.app.route('/')
        def index():
            return render_template_string(HTML_TEMPLATE)

        @self.app.route('/api/command', methods=['POST'])
        def handle_command():
            data = request.json or {}
            cmd = data.get('command', '')
            if self.jarvis and cmd:
                # Capture response output
                out_lines = []
                old_respond = self.jarvis.respond

                def _capture_respond(msg):
                    out_lines.append(msg)
                    old_respond(msg)

                self.jarvis.respond = _capture_respond
                try:
                    self.jarvis.process_command(cmd)
                finally:
                    self.jarvis.respond = old_respond

                resp_text = "\n".join(out_lines) if out_lines else "Directive Executed Successfully, Boss."
                return jsonify({"status": "ok", "response": resp_text})
            return jsonify({"status": "error", "response": "No active JARVIS core instance."})

    def start_portal(self) -> str:
        """Starts local network web portal for iPad access in background thread."""
        ip = self.get_local_ip()
        url = f"http://{ip}:{self.port}"
        
        def _run():
            import logging
            log = logging.getLogger('werkzeug')
            log.setLevel(logging.ERROR)
            self.app.run(host='0.0.0.0', port=self.port, debug=False, use_reloader=False, load_dotenv=False)

        if not self.server_thread or not self.server_thread.is_alive():
            self.server_thread = threading.Thread(target=_run, daemon=True)
            self.server_thread.start()

        return url
