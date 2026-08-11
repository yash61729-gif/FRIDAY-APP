import time
import threading
import config

class PomodoroTimerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Stark Focus Sprint & Pomodoro Timer Engine.
    Runs 25-minute focus sprints with chime notifications and sound alerts.
    """
    def __init__(self):
        self.is_running = False
        self.current_thread = None

    def start_focus_sprint(self, minutes: int = 25) -> str:
        """Starts background Pomodoro Focus Sprint."""
        if self.is_running:
            return f"Focus sprint already active, {config.USER_NAME}!"

        def _sprint_routine():
            self.is_running = True
            print(f"\n[⏱️ STARK FOCUS]: 🎯 Starting {minutes}-minute Focus Sprint for {config.USER_NAME}! Stay locked in!")
            time.sleep(minutes * 60)
            self.is_running = False
            print(f"\n[⏱️ STARK FOCUS]: 🔔 Sprint Complete, {config.USER_NAME}! Time for a 5-minute break! ☕")

        self.current_thread = threading.Thread(target=_sprint_routine, daemon=True)
        self.current_thread.start()
        return f"🎯 {minutes}-Minute Stark Focus Sprint initialized, {config.USER_NAME}! Timer is active in the background. ⏱️"

# Alias for backward compatibility
PomodoroFocusTimer = PomodoroTimerEngine
