import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import time
import subprocess
import config

def launch_fastmcp_server():
    """Launches FastMCP SSE Brain Server in isolated background process."""
    print("[Master Launcher] 🧠 Starting FastMCP SSE Brain Server (Port 8000)...")
    cmd = [sys.executable, os.path.join(config.BASE_DIR, "mcp_server", "run_mcp_server.py")]
    return subprocess.Popen(cmd)

def launch_cyber_hud_subprocess():
    """Launches Floating Stark Arc Reactor Cyber HUD in an isolated process to satisfy macOS Cocoa main-thread rule."""
    print("[Master Launcher] ⚛️ Launching Floating Arc Reactor Cyber HUD...")
    hud_cmd = (
        "import sys, os; "
        f"sys.path.insert(0, '{config.BASE_DIR}'); "
        "from ui.live_cyber_hud import FloatingStarkCyberHUD; "
        "hud = FloatingStarkCyberHUD(); "
        "hud.run()"
    )
    return subprocess.Popen([sys.executable, "-c", hud_cmd])

def main():
    print("=" * 80)
    print("  ✦ STARK INDUSTRIES J.A.R.V.I.S. MARK LXXXV MASTER SYSTEM LAUNCHER ✦")
    print("  Activating All Subsystems Simultaneously:")
    print("    1. 🧠 FastMCP Decoupled SSE Brain Server (Port 8000)")
    print("    2. ⚛️ Floating Stark Arc Reactor Cyber HUD Window (Subprocess Isolated)")
    print("    3. 🎙️ LiveKit Real-Time Voice Agent & Multi-Model Intelligence Matrix")
    print("    4. 💻 Master Interactive Directive Matrix")
    print("=" * 80 + "\n")

    # 1. Start FastMCP Server
    mcp_proc = launch_fastmcp_server()
    time.sleep(1.0)

    # 2. Launch Cyber HUD in isolated process (Satisfies macOS Cocoa main thread requirement)
    hud_proc = launch_cyber_hud_subprocess()
    time.sleep(1.0)

    # 3. Launch Master Interactive Suite with LiveKit & Multi-Model Voice Pipeline
    print("[Master Launcher] 🚀 All Stark Core Systems Online & Operational!\n")
    try:
        from main import JarvisAssistant
        app = JarvisAssistant()
        app.run()
    finally:
        print("\n[Master Launcher] Cleaning up background processes...")
        try:
            mcp_proc.terminate()
        except Exception:
            pass
        try:
            hud_proc.terminate()
        except Exception:
            pass

if __name__ == "__main__":
    main()
