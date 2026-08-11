import os
import json
import config

class StickyNotesEngine:
    """
    JARVIS Voice Notepad & Desktop Sticky Notes Dashboard.
    Persists quick notes and action items in data/sticky_notes.json.
    """
    def __init__(self, notes_file=os.path.join(config.DATA_DIR, "sticky_notes.json")):
        self.notes_file = notes_file
        self.notes = []
        self.load_notes()

    def load_notes(self):
        """Loads sticky notes from JSON file."""
        if os.path.exists(self.notes_file):
            try:
                with open(self.notes_file, "r", encoding="utf-8") as f:
                    self.notes = json.load(f)
            except Exception as e:
                print(f"[Sticky Notes] Load warning: {e}")

    def save_notes(self):
        """Saves sticky notes to JSON file."""
        try:
            with open(self.notes_file, "w", encoding="utf-8") as f:
                json.dump(self.notes, f, indent=4)
        except Exception as e:
            print(f"[Sticky Notes] Save warning: {e}")

    def add_note(self, content: str) -> str:
        """Adds a new sticky note."""
        clean_text = content.strip()
        if not clean_text:
            return f"Note content cannot be empty, {config.USER_NAME}."

        self.notes.append(clean_text)
        self.save_notes()
        return f"Sticky Note saved: '{clean_text}', {config.USER_NAME}! 📝"

    def read_notes(self) -> str:
        """Reads all saved sticky notes."""
        if not self.notes:
            return f"No sticky notes currently saved in your dashboard, {config.USER_NAME}."

        output = f"STARK STICKY NOTES DASHBOARD ({len(self.notes)} items):\n"
        for idx, note in enumerate(self.notes, 1):
            output += f"  [{idx}] {note}\n"
        return output

    def clear_notes(self) -> str:
        """Clears all saved sticky notes."""
        self.notes = []
        self.save_notes()
        return f"All sticky notes cleared from dashboard, {config.USER_NAME}."
