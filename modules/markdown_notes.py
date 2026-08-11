import os
import config

class MarkdownNotesEngine:
    """
    JARVIS / F.R.I.D.A.Y. Holographic Markdown Notes Engine.
    Creates, lists, and reads markdown notes saved in data/notes.
    """
    def __init__(self):
        self.notes_dir = os.path.join(config.DATA_DIR, "notes")
        os.makedirs(self.notes_dir, exist_ok=True)

    def create_note(self, title: str, content: str = "") -> str:
        """Creates a markdown note."""
        clean_title = "".join([c for c in title if c.isalnum() or c in " _-"]).strip().replace(" ", "_").lower()
        if not clean_title:
            clean_title = "stark_quick_note"

        filepath = os.path.join(self.notes_dir, f"{clean_title}.md")
        if not content:
            content = f"# {title.title()}\nSaved note created by {config.USER_NAME} on F.R.I.D.A.Y. Matrix."

        with open(filepath, "w") as f:
            f.write(content)

        return f"📝 Markdown Note Created, {config.USER_NAME}!\nSaved: '{filepath}' 📄"

    def list_notes(self) -> str:
        """Lists saved markdown notes."""
        files = [f for f in os.listdir(self.notes_dir) if f.endswith(".md")]
        if not files:
            return f"📝 Saved Notes ({config.USER_NAME}): No markdown notes created yet."

        notes_str = "\n".join([f"  • {f}" for f in files])
        return f"📝 SAVED MARKDOWN NOTES ({config.USER_NAME}):\n{notes_str}"
