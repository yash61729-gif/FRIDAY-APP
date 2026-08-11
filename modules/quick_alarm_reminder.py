import time
import threading
import config

class QuickAlarmReminderEngine:
    """
    JARVIS / F.R.I.D.A.Y. Quick Countdown Alarm & Reminder Engine.
    Sets countdown reminders with audio beeps and system alerts.
    """
    def __init__(self):
        pass

    def set_reminder(self, minutes: int, message: str) -> str:
        """Sets a background countdown reminder."""
        if minutes <= 0:
            minutes = 1
        if not message:
            message = "Stark Reminder Active!"

        def _reminder_routine():
            print(f"\n[⏰ STARK REMINDER]: 🔔 Timer set for {minutes} minute(s): '{message}'")
            time.sleep(minutes * 60)
            print(f"\n[⏰ REMINDER ALERT]: 🚨 {config.USER_NAME}! Reminder: '{message}' 🔔")
            if config.SYSTEM_OS == "Darwin":
                import os
                os.system("osascript -e 'beep 3'")

        t = threading.Thread(target=_reminder_routine, daemon=True)
        t.start()
        return f"⏰ Reminder set for {minutes} minute(s), {config.USER_NAME}! Message: '{message}' 🔔"
