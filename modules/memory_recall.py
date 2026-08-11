import os
import json
import config

class MemoryRecallEngine:
    """
    JARVIS Long-Term Personal Memory & Thought Recall Engine.
    Persists user facts, preferences, goals, and thoughts in data/user_memory.json.
    """
    def __init__(self, memory_file=os.path.join(config.DATA_DIR, "user_memory.json")):
        self.memory_file = memory_file
        self.memories = {}
        self.load_memories()

    def load_memories(self):
        """Loads user facts from JSON file."""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, "r", encoding="utf-8") as f:
                    self.memories = json.load(f)
            except Exception as e:
                print(f"[Memory Recall] Load warning: {e}")

    def save_memories(self):
        """Saves user facts to JSON file."""
        try:
            with open(self.memory_file, "w", encoding="utf-8") as f:
                json.dump(self.memories, f, indent=4)
        except Exception as e:
            print(f"[Memory Recall] Save warning: {e}")

    def remember_fact(self, fact_text: str) -> str:
        """Stores a new fact or preference about the user."""
        clean_text = fact_text.strip()
        if not clean_text:
            return f"Fact cannot be empty, {config.USER_NAME}."

        key = f"fact_{len(self.memories) + 1}"
        self.memories[key] = clean_text
        self.save_memories()
        return f"Got it, my friend! I will remember that '{clean_text}' forever! 🧠✨"

    def recall_memories(self) -> str:
        """Recalls all remembered facts about the user."""
        if not self.memories:
            return f"I don't have any specific personal facts stored yet, {config.USER_NAME}. Tell me something like 'remember that my favorite food is pizza'!"

        output = f"PERSONAL MEMORY VAULT ({len(self.memories)} facts remembered):\n"
        for idx, (k, val) in enumerate(self.memories.items(), 1):
            output += f"  [{idx}] {val}\n"
        return output
