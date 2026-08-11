import random
import config

class DailyQuotesEngine:
    """
    JARVIS Leadership & Daily Motivation Engine.
    Delivers inspiring quotes from tech visionaries, scientists, and philosophers.
    """
    def __init__(self):
        self.quotes = [
            "\"The people who are crazy enough to think they can change the world are the ones who do.\" — Steve Jobs",
            "\"Persistence is very important. You should not give up unless you are forced to give up.\" — Elon Musk",
            "\"We can only see a short distance ahead, but we can see plenty there that needs to be done.\" — Alan Turing",
            "\"The mind is everything. What you think you become.\" — Buddha",
            "\"Imagination is more important than knowledge.\" — Albert Einstein",
            "\"Work hard in silence, let your success be your noise.\" — Frank Ocean"
        ]

    def get_motivation(self) -> str:
        """Returns random motivational quote."""
        q = random.choice(self.quotes)
        return f"💡 Daily Stark Motivation:\n  {q}, {config.USER_NAME}."
