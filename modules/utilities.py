import os
import time
import math
import threading
import datetime
import config

class UtilityManager:
    """
    Handles background timers, alarms, mathematical calculation, notes notepad, and time/date utilities.
    """
    def __init__(self, notes_file=config.NOTES_FILE):
        self.notes_file = notes_file

    def get_current_time(self) -> str:
        """Returns formatted current time."""
        now = datetime.datetime.now()
        return f"The current time is {now.strftime('%I:%M %p')}, {config.USER_NAME}."

    def get_current_date(self) -> str:
        """Returns formatted current date."""
        now = datetime.datetime.now()
        return f"Today is {now.strftime('%A, %B %d, %Y')}, {config.USER_NAME}."

    def calculate(self, expression: str) -> str:
        """
        Safely evaluates mathematical expressions (e.g. 25 * 4, sqrt(144), sin(45)).
        """
        try:
            # Clean expression string
            expr = expression.replace("x", "*").replace("divide", "/").replace("times", "*")
            
            # Safe evaluation environment with math library functions
            allowed_globals = {
                "__builtins__": None,
                "math": math,
                "abs": abs, "round": round, "min": min, "max": max,
                "sqrt": math.sqrt, "pow": math.pow, "sin": math.sin, "cos": math.cos,
                "tan": math.tan, "pi": math.pi, "e": math.e
            }
            result = eval(expr, allowed_globals)
            return f"The result of {expression} is: {result}, {config.USER_NAME}."
        except Exception as e:
            return f"Unable to calculate expression. Syntax error: {e}"

    def add_note(self, content: str) -> str:
        """Appends a text note to data/notes.txt."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            with open(self.notes_file, "a", encoding="utf-8") as f:
                f.write(f"[{timestamp}] {content}\n")
            return f"Note stored into local database, {config.USER_NAME}."
        except Exception as e:
            return f"Error storing note: {e}"

    def read_notes(self) -> str:
        """Reads all stored notes."""
        if not os.path.exists(self.notes_file):
            return f"No notes found in memory database, {config.USER_NAME}."

        try:
            with open(self.notes_file, "r", encoding="utf-8") as f:
                lines = f.readlines()
                if not lines:
                    return f"Notes log is currently empty, {config.USER_NAME}."
                notes_text = "".join(lines[-10:])  # Read last 10 notes
                return f"Recent Notes Log:\n{notes_text}"
        except Exception as e:
            return f"Error reading notes: {e}"

    def set_timer(self, seconds: int, label: str, callback_fn=None) -> str:
        """
        Sets a background countdown timer.
        """
        def _timer_worker():
            time.sleep(seconds)
            msg = f"ALERT: Timer completed! Notification: '{label}', {config.USER_NAME}."
            print(f"\n[JARVIS TIMER ALERT]: {msg}")
            if callback_fn:
                callback_fn(msg)

        t = threading.Thread(target=_timer_worker, daemon=True)
        t.start()
        return f"Timer configured for {seconds} seconds, {config.USER_NAME}."
