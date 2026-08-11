import os
import json
import time
import config

class HabitTrackerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Habit & Daily Routine Performance Engine.
    Tracks water intake, coding hours, exercise, and daily streaks.
    """
    def __init__(self):
        self.habit_file = os.path.join(config.DATA_DIR, "habits.json")
        self.load_habits()

    def load_habits(self):
        if not os.path.exists(self.habit_file):
            self.habits = {
                "water_glasses": 0,
                "coding_hours": 0,
                "focus_sessions": 0,
                "streak_days": 1,
                "last_active_date": time.strftime("%Y-%m-%d")
            }
            self.save_habits()
        else:
            try:
                with open(self.habit_file, "r") as f:
                    self.habits = json.load(f)
            except Exception:
                self.habits = {"water_glasses": 0, "coding_hours": 0, "focus_sessions": 0, "streak_days": 1}

    def save_habits(self):
        try:
            with open(self.habit_file, "w") as f:
                json.dump(self.habits, f, indent=4)
        except Exception as e:
            print(f"[Habit Tracker Warning] {e}")

    def log_water(self, glasses: int = 1) -> str:
        self.habits["water_glasses"] += glasses
        self.save_habits()
        return f"Logged {glasses} glass(es) of water, {config.USER_NAME}! Total today: {self.habits['water_glasses']} glasses 💧"

    def log_coding_session(self, hours: float = 1.0) -> str:
        self.habits["coding_hours"] += hours
        self.save_habits()
        return f"Great focus, {config.USER_NAME}! Logged {hours} hour(s) of coding. Total today: {self.habits['coding_hours']} hours 💻⚡"

    def get_habit_summary(self) -> str:
        return (
            f"🎯 DAILY PERFORMANCE & HABITS ({config.USER_NAME}):\n"
            f"💧 Water Intake: {self.habits.get('water_glasses', 0)} / 8 glasses\n"
            f"💻 Coding Time: {self.habits.get('coding_hours', 0)} hours\n"
            f"⏱️ Focus Sessions: {self.habits.get('focus_sessions', 0)} completed\n"
            f"🔥 Active Streak: {self.habits.get('streak_days', 1)} day(s)"
        )
