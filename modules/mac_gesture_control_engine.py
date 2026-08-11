import os
import sys
import subprocess
import config

class MacGestureControlEngine:
    """
    JARVIS Pro macOS System-Wide Hand Gesture Manager.
    Launches and manages system-wide app switching, Pro Gesture Studio software, and window motion gestures.
    """
    def __init__(self):
        self.process = None

    def open_gesture_studio(self) -> str:
        """Launches Pro Gesture Studio desktop GUI application."""
        script_path = os.path.join(config.BASE_DIR, "scripts", "run_gesture_studio.py")
        if os.path.exists(script_path):
            subprocess.Popen([sys.executable, script_path])
            return f"Launching JARVIS Pro Optical Hand Gesture Studio Software on your desktop, {config.USER_NAME}! 🖐️🎛️⚡"
        return "Gesture Studio software script not found."

    def start_gesture_control(self) -> str:
        """Launches final_gesture_master.py in an isolated subprocess."""
        if self.process and self.process.poll() is None:
            return f"macOS System Hand Gesture Automation is already running, {config.USER_NAME}!"

        script_path = os.path.join(config.BASE_DIR, "scripts", "final_gesture_master.py")
        if os.path.exists(script_path):
            self.process = subprocess.Popen([sys.executable, script_path])
            return f"Master macOS Hand Gesture Automation engaged, {config.USER_NAME}! Camera window opened on screen. You can now swipe left/right to switch apps, pinch to move windows, and use open palm for Mission Control! 🖐️👉👈"
        return "Gesture control script not found."

    def stop_gesture_control(self) -> str:
        """Stops hand gesture automation process."""
        if self.process and self.process.poll() is None:
            self.process.terminate()
            self.process = None
            return f"macOS Hand Gesture Automation disengaged, {config.USER_NAME}."
        return f"Gesture control was not active, {config.USER_NAME}."
