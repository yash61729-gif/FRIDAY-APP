import os
import sys
import subprocess
import config

class GestureScrollerEngine:
    """
    J.A.R.V.I.S. Real-Time Hand Gesture Tracking & Page Scroller.
    Spawns an isolated subprocess (scripts/gesture_tracker_app.py) for crash-proof operation.
    """
    def __init__(self):
        self.process = None

    def start_gesture_scrolling(self, duration_sec: int = 60) -> str:
        """Launches hand gesture tracking subprocess smoothly without blocking main JARVIS loop."""
        if self.process and self.process.poll() is None:
            return f"Hand Gesture Scroller is already running in an isolated process, {config.USER_NAME}!"

        script_path = os.path.join(config.BASE_DIR, "scripts", "gesture_tracker_app.py")
        if not os.path.exists(script_path):
            return f"Gesture tracker script not found at {script_path}, {config.USER_NAME}."

        try:
            print(f"\n[JARVIS Gesture Scroller] Spawning isolated tracker process: {script_path}")
            self.process = subprocess.Popen([sys.executable, script_path])
            return (
                f"STARK GESTURE VISION ONLINE: Isolated Hand Tracker process launched! 🖐️⚡\n"
                f"- Raise hand UP to Scroll UP\n"
                f"- Lower hand DOWN to Scroll DOWN\n"
                f"- Close camera window or type 'stop gesture scroll' to exit."
            )
        except Exception as e:
            return f"Failed to launch gesture tracker process, {config.USER_NAME}: {e}"

    def stop_gesture_scrolling(self) -> str:
        """Terminates active gesture tracker subprocess cleanly."""
        if self.process and self.process.poll() is None:
            try:
                self.process.terminate()
                self.process = None
                return f"Hand Gesture Scroller process terminated cleanly, {config.USER_NAME}."
            except Exception as e:
                return f"Error stopping gesture scroller process: {e}"

        return f"Hand Gesture Scroller is not currently running, {config.USER_NAME}."
