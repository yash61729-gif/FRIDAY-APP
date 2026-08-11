import subprocess
import config

class QuickLauncherEngine:
    """
    JARVIS Application Quick Launcher.
    Launches any installed application on macOS instantly.
    """
    def __init__(self):
        self.app_map = {
            "pycharm": "PyCharm",
            "vscode": "Visual Studio Code",
            "vs code": "Visual Studio Code",
            "chrome": "Google Chrome",
            "google chrome": "Google Chrome",
            "terminal": "Terminal",
            "iterm": "iTerm",
            "finder": "Finder",
            "spotify": "Spotify",
            "whatsapp": "WhatsApp",
            "telegram": "Telegram",
            "zoom": "zoom.us",
            "discord": "Discord",
            "calculator": "Calculator",
            "notes": "Notes",
            "settings": "System Settings",
            "system settings": "System Settings",
            "safari": "Safari",
            "brav": "Brave Browser",
            "brave": "Brave Browser"
        }

    def launch_app(self, app_name: str) -> str:
        """Launches target application by name on macOS."""
        clean_name = app_name.lower().strip()
        target_app = self.app_map.get(clean_name, app_name.title())

        print(f"\n[JARVIS Quick Launcher] Launching application: {target_app}...")

        if config.SYSTEM_OS == "Darwin":
            try:
                subprocess.Popen(["open", "-a", target_app])
                return f"Application '{target_app}' launched successfully, {config.USER_NAME}! 🚀"
            except Exception as e:
                return f"Unable to launch '{target_app}', {config.USER_NAME}: {e}"

        return f"Opening application '{target_app}' on system."
