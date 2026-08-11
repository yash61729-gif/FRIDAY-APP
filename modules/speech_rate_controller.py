import config

class SpeechRateControllerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Voice Speed & Synthesis Pitch Controller.
    Dynamically adjusts F.R.I.D.A.Y.'s voice speech rate (wpm) and pitch.
    """
    def __init__(self):
        self.current_rate = 175

    def set_voice_speed(self, mode: str) -> str:
        """Sets speech rate speed (fast/slow/normal)."""
        mode_lower = mode.lower()
        if "fast" in mode_lower:
            self.current_rate = 220
            speed_str = "Fast (220 WPM)"
        elif "slow" in mode_lower:
            self.current_rate = 130
            speed_str = "Slow (130 WPM)"
        else:
            self.current_rate = 175
            speed_str = "Normal (175 WPM)"

        return f"🔊 VOICE SYNTHESIS SPEED ({config.USER_NAME}): Speech rate calibrated to {speed_str} 🗣️"
