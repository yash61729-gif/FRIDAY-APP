import os
import subprocess
import time
import datetime
import psutil
import config

try:
    import pyautogui
    PYAUTOGUI_AVAILABLE = True
except ImportError:
    PYAUTOGUI_AVAILABLE = False

class SystemController:
    """
    Controls system hardware, processes, applications, volume, screenshots, and system metrics.
    Works across macOS, Windows, and Linux.
    """
    def __init__(self):
        pass

    def get_system_stats(self) -> dict:
        """
        Gathers hardware metrics: CPU percentage, RAM memory usage, Disk space, and Battery level.
        """
        cpu_percent = psutil.cpu_percent(interval=0.2)
        memory = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        battery_info = "N/A"
        if hasattr(psutil, "sensors_battery"):
            battery = psutil.sensors_battery()
            if battery:
                battery_info = f"{battery.percent}% ({'Plugged In' if battery.power_plugged else 'On Battery'})"

        return {
            "cpu": cpu_percent,
            "ram_used_gb": round(memory.used / (1024**3), 2),
            "ram_total_gb": round(memory.total / (1024**3), 2),
            "ram_percent": memory.percent,
            "disk_percent": disk.percent,
            "battery": battery_info,
            "os": config.SYSTEM_OS
        }

    def open_application(self, app_name: str) -> str:
        """
        Launches standard system applications (PyCharm, Chrome, Terminal, Calculator, etc.).
        """
        app = app_name.lower().strip()
        system = config.SYSTEM_OS

        if "chrome" in app:
            cmd = ["open", "-a", "Google Chrome"] if system == "Darwin" else (["start", "chrome"] if system == "Windows" else ["google-chrome"])
        elif "pycharm" in app:
            cmd = ["open", "-a", "PyCharm"] if system == "Darwin" else (["pycharm"] if system == "Linux" else ["start", "pycharm"])
        elif "terminal" in app or "console" in app or "cmd" in app:
            cmd = ["open", "-a", "Terminal"] if system == "Darwin" else (["start", "cmd"] if system == "Windows" else ["x-terminal-emulator"])
        elif "calculator" in app:
            cmd = ["open", "-a", "Calculator"] if system == "Darwin" else (["calc"] if system == "Windows" else ["gnome-calculator"])
        elif "notes" in app or "notepad" in app:
            cmd = ["open", "-a", "Notes"] if system == "Darwin" else (["notepad"] if system == "Windows" else ["gedit"])
        else:
            # General fallback open command
            cmd = ["open", "-a", app_name] if system == "Darwin" else [app_name]

        try:
            subprocess.Popen(cmd)
            return f"Launching application: {app_name}, {config.USER_NAME}."
        except Exception as e:
            return f"Unable to launch '{app_name}'. Error details: {e}"

    def adjust_volume(self, action: str) -> str:
        """
        Adjusts system volume (mute, unmute, up, down).
        """
        system = config.SYSTEM_OS
        try:
            if system == "Darwin":
                if action == "mute":
                    subprocess.run(["osascript", "-e", "set volume output muted true"])
                    return f"Master audio muted, {config.USER_NAME}."
                elif action == "unmute":
                    subprocess.run(["osascript", "-e", "set volume output muted false"])
                    return f"Master audio unmuted, {config.USER_NAME}."
                elif action == "up":
                    subprocess.run(["osascript", "-e", "set volume output volume ((output volume of (get volume settings)) + 15)"])
                    return f"Increasing output volume, {config.USER_NAME}."
                elif action == "down":
                    subprocess.run(["osascript", "-e", "set volume output volume ((output volume of (get volume settings)) - 15)"])
                    return f"Decreasing output volume, {config.USER_NAME}."
            elif system == "Windows" and PYAUTOGUI_AVAILABLE:
                if action == "mute":
                    pyautogui.press("volumemute")
                elif action == "up":
                    for _ in range(5): pyautogui.press("volumeup")
                elif action == "down":
                    for _ in range(5): pyautogui.press("volumedown")
                return f"Volume command executed, {config.USER_NAME}."
        except Exception as e:
            return f"Volume control error: {e}"

        return f"Volume control executed for {action}."

    def take_screenshot(self) -> str:
        """
        Captures a desktop screenshot and saves it in data/screenshots/.
        """
        filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath = os.path.join(config.SCREENSHOTS_DIR, filename)

        if PYAUTOGUI_AVAILABLE:
            try:
                shot = pyautogui.screenshot()
                shot.save(filepath)
                return f"Screen capture saved successfully at: {filename}, {config.USER_NAME}."
            except Exception as e:
                return f"Screenshot error: {e}"
        else:
            return f"PyAutoGUI package required for screen capture."
