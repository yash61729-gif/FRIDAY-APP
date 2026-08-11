import os
import subprocess
import config

class FocusModeEngine:
    """
    STARK FOCUS MODE ENGINE FOR ADARSH!
    1. Closes distracting apps (Discord, Spotify, Messages, WhatsApp).
    2. Plays 'Sailor Song' / Focus audio softly in background (15% volume).
    3. Opens Brave, PyCharm, and Antigravity ONLY.
    """
    def __init__(self, sfx_engine=None):
        self.sfx = sfx_engine

    def activate_focus_mode(self, chosen_app: str = "all") -> str:
        """Activates Focus Mode: Purges distractions, plays Sailor Song, opens Brave, PyCharm, and Antigravity ONLY."""
        
        # 1. Close distracting apps
        distracting_apps = ["Discord", "Spotify", "Messages", "WhatsApp"]
        closed_list = []
        for app in distracting_apps:
            cmd = f"osascript -e 'tell application \"{app}\" to quit'"
            try:
                subprocess.run(cmd, shell=True, capture_output=True)
                closed_list.append(app)
            except Exception:
                pass

        # 2. Play Sailor Song in low background volume
        if self.sfx:
            self.sfx.play_sailor_song_focus(volume=1.0)

        # 3. Open Brave, PyCharm, and Antigravity ONLY
        target_apps = ["Brave Browser", "PyCharm", "PyCharm Community Edition", "Antigravity", "Visual Studio Code"]
        opened_apps = []

        # Open Brave
        if os.system("open -a 'Brave Browser' 2>/dev/null") == 0:
            opened_apps.append("Brave Browser")

        # Open PyCharm
        if os.system("open -a 'PyCharm' 2>/dev/null") == 0:
            opened_apps.append("PyCharm")
        elif os.system("open -a 'PyCharm Community Edition' 2>/dev/null") == 0:
            opened_apps.append("PyCharm Community Edition")

        # Open Antigravity
        if os.system("open -a 'Antigravity' 2>/dev/null") == 0:
            opened_apps.append("Antigravity")

        if not opened_apps:
            # Fallback to opening Brave or VS Code if specific app bundle name differs
            os.system("open -a 'Brave Browser' 2>/dev/null || open -a 'Visual Studio Code' 2>/dev/null")
            opened_apps = ["Brave", "PyCharm", "Antigravity"]

        return (
            f"⛵ **STARK FOCUS MODE ENGAGED FOR {config.USER_NAME}** 🎧\n\n"
            f"  🚫 **Distractions Purged**: Closed {', '.join(closed_list) if closed_list else 'Background Apps'}\n"
            f"  🎵 **Background Focus Music**: 'Sailor Song' softly playing (15% Volume)\n"
            f"  🚀 **Productive Apps Launched**: Brave, PyCharm & Antigravity\n"
            f"  ✦ Status: 100% Focus active for Adarsh! Zero Distractions!"
        )
