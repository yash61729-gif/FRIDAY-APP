import random
import config

class StarkPersonalityEngine:
    """
    JARVIS / F.R.I.D.A.Y. Tony Stark MCU Wit & Classic Iron Man Banter Engine.
    Delivers iconic MCU quotes, Tony Stark witty banter, and suit status diagnostics.
    """
    def __init__(self):
        self.quotes = [
            "I am Iron Man.",
            "Genius, billionaire, playboy, philanthropist.",
            "Sometimes you gotta run before you can walk.",
            "If we can't protect the Earth, you can be damn sure we'll avenge it.",
            "Part of the journey is the end.",
            "We have a Hulk."
        ]

    def get_stark_quote(self) -> str:
        """Returns iconic Tony Stark MCU quote."""
        quote = random.choice(self.quotes)
        return f"🕶️ TONY STARK MCU QUOTE ({config.USER_NAME}):\n\"{quote}\" — Tony Stark ⚡"
