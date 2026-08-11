import json
import os
import config

class MemoryManager:
    """
    Manages short-term and long-term memory for JARVIS.
    Saves user preferences, custom facts, and recent conversation history.
    """
    def __init__(self, memory_file=config.MEMORY_FILE):
        self.memory_file = memory_file
        self.data = {
            "user_name": config.USER_NAME,
            "assistant_name": config.ASSISTANT_NAME,
            "custom_facts": {},
            "history": []
        }
        self.load_memory()

    def load_memory(self):
        """Loads memory from JSON file if available."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    self.data.update(loaded)
            except Exception as e:
                print(f"[Memory] Error loading memory: {e}")

    def save_memory(self):
        """Saves current state to JSON file."""
        try:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print(f"[Memory] Error saving memory: {e}")

    def add_interaction(self, user_text: str, response_text: str):
        """Appends user query and JARVIS response to conversation history."""
        self.data["history"].append({
            "user": user_text,
            "jarvis": response_text
        })
        # Keep last 20 interactions for short-term context
        if len(self.data["history"]) > 20:
            self.data["history"] = self.data["history"][-20:]
        self.save_memory()

    def get_recent_history(self, count: int = 5):
        """Returns the last N interactions."""
        return self.data["history"][-count:]

    def set_fact(self, key: str, value: str):
        """Stores a custom key-value fact."""
        self.data["custom_facts"][key.lower()] = value
        self.save_memory()

    def get_fact(self, key: str):
        """Retrieves a stored fact."""
        return self.data["custom_facts"].get(key.lower())

    def clear_history(self):
        """Clears stored conversation history."""
        self.data["history"] = []
        self.save_memory()
