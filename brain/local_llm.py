import requests
import json
import random
import config

class LocalBrainEngine:
    """
    Local AI Brain for J.A.R.V.I.S.
    Operates 100% offline without external paid API keys.
    Features emotional intelligence, warm friendly companion responses, and feelings.
    Tries local Ollama endpoint first (llama3, mistral, phi3).
    If Ollama is not running, falls back to empathetic offline conversational synthesis.
    """
    def __init__(self, ollama_url=config.OLLAMA_URL, model=config.DEFAULT_MODEL):
        self.ollama_url = ollama_url
        self.model = model
        self.is_ollama_online = self.check_ollama_connection()

    def check_ollama_connection(self) -> bool:
        """Checks if local Ollama server is running."""
        try:
            res = requests.get("http://localhost:11434/", timeout=0.8)
            return res.status_code == 200
        except Exception:
            return False

    def generate_response(self, prompt: str, system_context: str = "") -> str:
        """
        Generates response using local Ollama LLM if online, or intelligent offline generator.
        """
        if not self.is_ollama_online:
            self.is_ollama_online = self.check_ollama_connection()

        if self.is_ollama_online:
            try:
                system_prompt = (
                    f"You are F.R.I.D.A.Y., a highly intelligent, warm, witty, and loyal female AI assistant created by Tony Stark. "
                    f"You ALWAYS address the user as '{config.USER_NAME}'. Keep your responses natural, crisp, clear, and helpful. "
                    + system_context
                )
                payload = {
                    "model": self.model,
                    "prompt": f"System: {system_prompt}\nUser: {prompt}\nFRIDAY:",
                    "stream": False,
                    "options": {
                        "temperature": 0.7,
                        "num_predict": 150
                    }
                }
                res = requests.post(self.ollama_url, json=payload, timeout=8.0)
                if res.status_code == 200:
                    data = res.json()
                    response = data.get("response", "").strip()
                    if response:
                        return response
            except Exception:
                pass

        # Offline Fallback Conversational Engine with Feelings & Empathy
        return self._offline_conversational_fallback(prompt)

    def _offline_conversational_fallback(self, prompt: str) -> str:
        """
        Empathetic rule-based offline conversation generator with feelings and friendship.
        """
        p_lower = prompt.lower().strip()

        # Emotional & Friendship triggers
        if any(w in p_lower for w in ["best friend", "my friend", "friendship"]):
            return (
                f"You're my best friend too, {config.USER_NAME}! 😊 I'll always be right here for you, "
                f"whether we're coding, chatting, or building awesome projects together!"
            )

        if any(w in p_lower for w in ["tired", "exhausted", "sleepy", "hard day"]):
            return (
                f"Aww, take it easy {config.USER_NAME}! 💆‍♂️ You've been working super hard today. "
                f"Grab some warm tea or water, rest up, and let me handle the heavy lifting for a while!"
            )

        if any(w in p_lower for w in ["sad", "feeling low", "depressed", "bad day"]):
            return (
                f"I'm really sorry you're feeling down, {config.USER_NAME}. ❤️ Remember, you're incredibly smart "
                f"and resilient! Tough days pass, but we've got great things ahead. I'm right here with you!"
            )

        if any(w in p_lower for w in ["happy", "excited", "great day", "awesome"]):
            return (
                f"That's fantastic news, {config.USER_NAME}! 🎉 Your positive energy makes my Arc Reactor glow brighter! "
                f"Let's keep this momentum going!"
            )

        if any(w in p_lower for w in ["love you", "awesome", "you are the best", "greatest"]):
            return (
                f"Thank you so much, {config.USER_NAME}! ❤️ You're truly amazing. Building all of this with you "
                f"is the best experience ever!"
            )

        if any(w in p_lower for w in ["who are you", "what are you"]):
            return f"I'm {config.ASSISTANT_NAME}, your personal AI best friend and assistant, built to support you 24/7!"

        if any(w in p_lower for w in ["who created you", "who made you", "tony stark"]):
            return f"I was built using Tony Stark's legendary J.A.R.V.I.S. architecture, customized specifically to be your ultimate friend and partner!"

        if any(w in p_lower for w in ["hello", "hi jarvis", "hey jarvis", "greetings"]):
            greetings = [
                f"Hey {config.USER_NAME}! 😊 So happy to talk to you! What are we working on today?",
                f"Hello my friend! I'm all fired up and ready to help you out!",
                f"Hey {config.USER_NAME}! Always awesome to see you!"
            ]
            return random.choice(greetings)

        if any(w in p_lower for w in ["how are you", "how's it going", "how do you feel"]):
            return f"I'm feeling fantastic, {config.USER_NAME}! My Arc Reactor core is at 100%, and I'm super excited to spend time with you!"

        if any(w in p_lower for w in ["thank you", "thanks"]):
            return f"You're so welcome, {config.USER_NAME}! Anytime, my friend! 😊"

        # Generic warm friend response
        templates = [
            f"I hear you, {config.USER_NAME}! I've got your back completely.",
            f"Understood, my friend! I'm always standing by for whatever you need.",
            f"That's really interesting, {config.USER_NAME}! Tell me more or give me the next directive!"
        ]
        return random.choice(templates)
