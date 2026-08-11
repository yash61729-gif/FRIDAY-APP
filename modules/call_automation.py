import os
import re
import time
import subprocess
import webbrowser
import config
from modules.whatsapp_automation import WhatsAppAutomationEngine

class CallAutomationEngine:
    """
    JARVIS WhatsApp Voice Call Telephony Engine.
    Initiates DIRECT WhatsApp Voice Calls on macOS using WhatsApp Mac App & native AppleScript call trigger!
    Rings target contact on WhatsApp directly!
    """
    def __init__(self, whatsapp_engine: WhatsAppAutomationEngine = None):
        self.whatsapp = whatsapp_engine if whatsapp_engine else WhatsAppAutomationEngine()

    def make_call(self, target: str) -> str:
        """
        Dials DIRECT WhatsApp Voice Call to target contact (Rishu Dav, Ankit, or both).
        """
        t = target.lower().strip()

        # Handle 'both', 'both of them', 'rishu and ankit'
        if any(kw in t for kw in ["both", "both of them", "rishu and ankit", "ankit and rishu"]):
            phone_rishu = self.whatsapp.get_contact_phone("rishu dav")
            phone_ankit = self.whatsapp.get_contact_phone("ankit")

            if not phone_rishu: phone_rishu = "+916204315489"
            if not phone_ankit: phone_ankit = "+918619114535"

            # Direct WhatsApp Voice Call Rishu Dav then Ankit
            self._trigger_whatsapp_call("Rishu Dav", phone_rishu)
            time.sleep(4)
            self._trigger_whatsapp_call("Ankit", phone_ankit)

            return (
                f"WHATSAPP VOICE CALL TELEPHONY ACTIVE: Initiating WhatsApp Voice Calls to both Rishu Dav ({phone_rishu}) "
                f"and Ankit ({phone_ankit}), {config.USER_NAME}! 📞💬"
            )

        # Handle single contact or direct phone number
        phone_match = re.search(r"(\+?\d{10,15})", target)
        if phone_match:
            phone_number = phone_match.group(1)
            contact_name = phone_number
        else:
            contact_name = target.title()
            resolved_phone = self.whatsapp.get_contact_phone(t)
            if resolved_phone:
                phone_number = resolved_phone
            else:
                return (
                    f"Unable to find phone number for '{target}', {config.USER_NAME}. "
                    f"Please save their contact first: 'save contact {target} phone +91XXXXXXXXXX'"
                )

        self._trigger_whatsapp_call(contact_name, phone_number)
        return f"WHATSAPP VOICE CALL DIALED for {contact_name} ({phone_number}), {config.USER_NAME}! Ringing their WhatsApp now! 📞💬"

    def _trigger_whatsapp_call(self, name: str, phone_number: str):
        """Ensures WhatsApp is launched, opens contact chat, and triggers voice call via AppleScript."""
        clean_phone = re.sub(r"[^\d]", "", phone_number)

        print(f"\n[JARVIS WhatsApp Voice Call] Dialing WhatsApp call for {name} (+{clean_phone})...")

        if config.SYSTEM_OS == "Darwin":
            # 1. Ensure WhatsApp Mac App is running
            try:
                subprocess.run(["open", "-a", "WhatsApp"], check=False)
                time.sleep(1.0)
            except Exception as e:
                print(f"[WhatsApp Launch Error] {e}")

            # 2. Open target chat window in WhatsApp Mac App
            native_url = f"whatsapp://send?phone={clean_phone}"
            try:
                subprocess.run(["open", native_url], check=False)
                time.sleep(1.5)
            except Exception as e:
                print(f"[WhatsApp Deep Link Error] {e}")

            # 3. Execute AppleScript to focus WhatsApp and press Cmd+Shift+C (WhatsApp Voice Call shortcut)
            applescript_code = """
            tell application "WhatsApp" to activate
            delay 0.8
            tell application "System Events"
                tell process "WhatsApp"
                    keystroke "c" using {command down, shift down}
                    delay 0.6
                    keystroke return
                    delay 0.3
                    keystroke return
                end tell
            end tell
            """
            try:
                subprocess.Popen(["osascript", "-e", applescript_code])
                return
            except Exception as e:
                print(f"[AppleScript WhatsApp Call Warning] {e}")

        # Fallback to Web
        webbrowser.open(f"https://web.whatsapp.com/send?phone={clean_phone}")
