import subprocess
import config

class ClipboardManagerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Cyber Clipboard Vault & History Engine.
    Reads current clipboard contents and saves clipboard history.
    """
    def __init__(self):
        self.history = []

    def get_clipboard_content(self) -> str:
        """Fetches current text from macOS clipboard via pbpaste."""
        if config.SYSTEM_OS == "Darwin":
            try:
                res = subprocess.run(["pbpaste"], capture_output=True, text=True, timeout=2)
                text = res.stdout.strip()
                if text:
                    if text not in self.history:
                        self.history.append(text)
                        if len(self.history) > 10:
                            self.history.pop(0)
                    return f"📋 CURRENT CLIPBOARD ({config.USER_NAME}):\n\"{text[:250]}\""
            except Exception:
                pass

        return f"📋 Clipboard History Vault ({config.USER_NAME}): Empty or System Restricted."

    def get_clipboard_history(self) -> str:
        """Returns recent clipboard items."""
        if not self.history:
            self.get_clipboard_content()

        if not self.history:
            return f"📋 Clipboard History ({config.USER_NAME}): No items recorded yet."

        history_str = "\n".join([f"  {idx+1}. \"{item[:60]}...\"" for idx, item in enumerate(self.history[-5:])])
        return f"📋 RECENT CLIPBOARD HISTORY ({config.USER_NAME}):\n{history_str}"
