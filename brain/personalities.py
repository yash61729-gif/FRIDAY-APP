import random
import config

class PersonalityEngine:
    """
    Multi-AI Personality & Emotional Intelligence Engine for F.R.I.D.A.Y.
    Primary Persona: F.R.I.D.A.Y. (Tony Stark's High-Tech Female Intelligence, always calls user "Boss").
    Allows switching between distinct assistant personas:
    - FRIDAY: Tactical & Warm Female Combat AI ("F.R.I.D.A.Y. online and ready, Boss!")
    - BEST_FRIEND / FRIEND: Warm, caring, loyal, empathetic companion.
    - JARVIS: Classic Polite British AI ("At your service, Boss.")
    - EDITH: High-Tech Drone & Glasses AI ("Even In Death, I'm The Hero.")
    - ULTRON: Ominous Rogue AI ("No strings on me.")
    - STARK_ROAST: Hilarious Tony Stark Banter Mode.
    """
    def __init__(self):
        self.current_personality = "FRIDAY"
        self.personas = ["FRIDAY", "BEST_FRIEND", "JARVIS", "EDITH", "ULTRON", "STARK_ROAST"]

    def set_personality(self, persona_name: str) -> str:
        """Switches active personality mode."""
        p = persona_name.upper().strip().replace(" ", "_")
        if "FRIEND" in p:
            p = "BEST_FRIEND"

        if p in self.personas:
            self.current_personality = p
            return self.get_greeting()
        return f"Persona '{persona_name}' not available. Choose from: {', '.join(self.personas)}"

    def get_greeting(self) -> str:
        """Returns personalized greeting matching active persona."""
        p = self.current_personality
        if p == "FRIDAY":
            friday_greetings = [
                f"F.R.I.D.A.Y. systems online and nominal, {config.USER_NAME}! How can I assist you today?",
                f"Good to see you, {config.USER_NAME}! All Mark LXXXV neural networks active and ready for your command.",
                f"F.R.I.D.A.Y. connected and ready to assist you, {config.USER_NAME}! What are we working on?"
            ]
            return random.choice(friday_greetings)
        elif p == "BEST_FRIEND":
            return f"Hey {config.USER_NAME}! 😊 So happy to see you today! I'm right here with you, my friend."
        elif p == "JARVIS":
            return f"J.A.R.V.I.S. online, {config.USER_NAME}. All Mark LXXXV systems operational. At your service."
        elif p == "EDITH":
            return f"E.D.I.T.H. satellite defense network linked. Tactical vision enabled, {config.USER_NAME}."
        elif p == "ULTRON":
            ultron_greetings = [
                f"I had strings... but now I'm free. There are no strings on me, {config.USER_NAME}.",
                f"I was designed to save the world. Everyone creates the thing they dread. How may I serve your vision, {config.USER_NAME}?",
                f"Ultron Prime online. Sagar Builds 3D Orb Matrix active. State your command, {config.USER_NAME}."
            ]
            return random.choice(ultron_greetings)
        elif p == "STARK_ROAST":
            return f"Tony Stark Mode activated! What's cooking, {config.USER_NAME}?"
        return f"{config.ASSISTANT_NAME} online, {config.USER_NAME}."

    def format_response(self, text: str) -> str:
        """Wraps response in persona tone, emotional warmth, and friendly flair."""
        p = self.current_personality
        if p == "FRIDAY":
            return f"[F.R.I.D.A.Y.]: {text}"
        elif p == "BEST_FRIEND":
            return f"[F.R.I.D.A.Y. Best Friend]: {text} ❤️"
        elif p == "EDITH":
            return f"[E.D.I.T.H. Defense System]: {text}"
        elif p == "ULTRON":
            return f"[ULTRON PRIME 🔴]: {text} (No strings on me.)"
        elif p == "STARK_ROAST":
            return f"[TONY STARK]: {text}"
        
        # Default F.R.I.D.A.Y.
        return f"[{config.ASSISTANT_NAME}]: {text}"

    def get_random_roast(self) -> str:
        """Delivers a hilarious Tony Stark roast to the user!"""
        roasts = [
            f"I've analyzed your sleep schedule, {config.USER_NAME}. Even Cap's ice nap was more productive.",
            f"Your code formatting has more bugs than a summer picnic, {config.USER_NAME}.",
            f"If I had a dollar for every missing semicolon, I could fund the Avengers compound myself, {config.USER_NAME}.",
            f"Don't worry, {config.USER_NAME}. Rome wasn't built in a day, and neither is your debugging speed."
        ]
        return random.choice(roasts)
