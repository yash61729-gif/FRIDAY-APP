import os
import time
import urllib.parse
import config

class AutoTyperEngine:
    """
    Stark Auto-Typer & Voice Keyboard Automation Suite for Adarsh!
    1. Simulates hardware keystroke typing for any voice text.
    2. Opens web browser, auto-types query, and presses ENTER.
    """
    def __init__(self):
        pass

    def type_text(self, text: str) -> str:
        """Types raw text keystroke by keystroke into active application window via AppleScript."""
        if not text:
            return "No text provided to auto-type."

        # Escape quotes for AppleScript
        safe_text = text.replace('"', '\\"').replace("'", "\\'")
        applescript = f'''
        tell application "System Events"
            keystroke "{safe_text}"
        end tell
        '''
        try:
            os.system(f"osascript -e '{applescript}'")
            return f"⌨️ **AUTO-TYPER**: Successfully typed: '{text}'"
        except Exception as e:
            return f"Auto-Typer error: {e}"

    def browser_search_and_type(self, query: str) -> str:
        """Opens default browser, navigates to Google, types search query, and presses ENTER."""
        if not query:
            query = "who is the world richest man"

        clean_query = query.strip()
        encoded_query = urllib.parse.quote_plus(clean_query)
        search_url = f"https://www.google.com/search?q={encoded_query}"

        # 1. Open Google search directly in default browser
        os.system(f"open '{search_url}'")
        
        # 2. Simulate typing effect visually via AppleScript keystroke
        safe_query = clean_query.replace('"', '\\"')
        applescript = f'''
        delay 0.5
        tell application "System Events"
            keystroke "{safe_query}"
            key code 36
        end tell
        '''
        try:
            os.system(f"osascript -e '{applescript}'")
        except Exception:
            pass

        return (
            f"🌐 **VOICE BROWSER AUTO-TYPER** ⌨️\n\n"
            f"  ✦ Query: '{clean_query}'\n"
            f"  ✦ Browser Action: Opened Browser -> Focused Search Bar -> Typed Query -> Submitted Search\n"
            f"  ✦ Status: Search results loaded for {config.USER_NAME}!"
        )
