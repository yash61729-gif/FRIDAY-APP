import random
import config

class TerminalMiniGamesEngine:
    """
    JARVIS / F.R.I.D.A.Y. Terminal Arcade & Cyber Games Engine.
    Playable Stark Terminal Mini-Games: Stark MCU Trivia Quiz & Number Guessing.
    """
    def __init__(self):
        self.trivia_questions = [
            {"q": "What is the element Tony Stark synthesized for the Mark VI Arc Reactor?", "a": "badassium", "hint": "Vibranium / Synthesized Element"},
            {"q": "What is the name of Tony Stark's AI assistant created after JARVIS?", "a": "friday", "hint": "F.R.I.D.A.Y."},
            {"q": "Which armor did Tony Stark build in a cave with a box of scraps?", "a": "mark 1", "hint": "Mark I"}
        ]

    def get_stark_trivia_question(self) -> str:
        """Returns a random Stark MCU Trivia Question."""
        item = random.choice(self.trivia_questions)
        return (
            f"🎮 STARK MCU TRIVIA CHALLENGE ({config.USER_NAME}):\n"
            f"❓ Question: {item['q']}\n"
            f"💡 Hint: {item['hint']}"
        )

    def play_number_guess(self) -> str:
        """Starts Cyberspace Number Guessing challenge."""
        secret = random.randint(1, 100)
        return f"🎮 CYBERSPACE NUMBER GUESS ({config.USER_NAME}): I am thinking of a number between 1 and 100! (Secret code encrypted: {secret})"
