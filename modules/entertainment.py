import random
import requests
import config

class EntertainmentSuite:
    """
    Stark Entertainment & Easter Eggs Suite for J.A.R.V.I.S. Mark 85.
    Delivers developer jokes, MCU easter eggs, fortune teller, coin flip, dice roll, and randomizer.
    """
    def __init__(self):
        pass

    def get_developer_joke(self) -> str:
        """Fetches developer jokes or falls back to built-in jokes."""
        try:
            res = requests.get("https://official-joke-api.appspot.com/jokes/programming/random", timeout=3.0)
            if res.status_code == 200:
                data = res.json()[0]
                return f"💡 Developer Joke:\n  Setup: {data.get('setup')}\n  Punchline: {data.get('punchline')}"
        except Exception:
            pass

        fallback_jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "There are 10 types of people in the world: Those who understand binary, and those who don't.",
            "A SQL query walks into a bar, walks up to two tables and asks: 'Can I join you?'",
            "Why did the developer go broke? Because he used up all his cache!",
            "Software Development: Turning coffee into code since 1970."
        ]
        return f"💡 Developer Joke: {random.choice(fallback_jokes)}"

    def get_mcu_quote(self) -> str:
        """Returns legendary Tony Stark / MCU quote."""
        quotes = [
            "\"I am Iron Man.\" — Tony Stark (Avengers: Endgame)",
            "\"Sometimes you gotta run before you can walk.\" — Tony Stark (Iron Man)",
            "\"No amount of money ever bought a second of time.\" — Tony Stark (Avengers: Endgame)",
            "\"If we can't accept a limitation, we're no better than the bad guys.\" — Tony Stark (Civil War)",
            "\"It's not about how much we lost. It's about how much we have left.\" — Tony Stark",
            "\"What is the point of owning a race car if you can't drive it?\" — Tony Stark"
        ]
        return f"✨ MCU Quote:\n  {random.choice(quotes)}"

    def flip_coin(self) -> str:
        """Flips a Stark coin (Heads or Tails)."""
        res = random.choice(["HEADS 🪙", "TAILS 🪙"])
        return f"Stark Coin Flip Result: {res}, {config.USER_NAME}."

    def roll_dice(self, sides: int = 6) -> str:
        """Rolls N-sided dice."""
        val = random.randint(1, sides)
        return f"Quantum Dice Roll (d{sides}): You rolled a {val}! 🎲"

    def fortune_teller(self) -> str:
        """Jarvis 8-Ball Fortune Prediction."""
        fortunes = [
            "My telemetry sensors indicate 100% certainty of success!",
            "Outlook highly favorable, Sir.",
            "System probability analysis says: Go for it!",
            "My neural net suggests waiting for more data.",
            "Repulsor sensors say: Better not count on it right now.",
            "All signs point to legendary victory!"
        ]
        return f"🔮 JARVIS Oracle Prediction: {random.choice(fortunes)}"

    def decide_choice(self, choices_str: str) -> str:
        """Randomly picks between user choices separated by 'or'."""
        options = [c.strip() for c in choices_str.split(" or ") if c.strip()]
        if len(options) >= 2:
            winner = random.choice(options)
            return f"JARVIS Decision Engine recommends: '{winner.upper()}', {config.USER_NAME}!"
        return f"Please give me two or more choices separated by 'or' (e.g. 'coffee or tea')."
