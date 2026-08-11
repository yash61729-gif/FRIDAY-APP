import os
import json
import subprocess
import webbrowser
import urllib.parse
import re
import config

class WhatsAppAutomationEngine:
    """
    JARVIS WhatsApp & Contact Book Automation Engine.
    - Manages persistent contacts database (data/contacts.json).
    - Resolves contact names (e.g. 'Rishu Dav') to phone numbers automatically.
    - Launches native WhatsApp Desktop App on macOS (whatsapp://) or WhatsApp Web.
    """
    def __init__(self, contacts_file=os.path.join(config.DATA_DIR, "contacts.json")):
        self.contacts_file = contacts_file
        self.contacts = {
            "rishu dav": "+916204315489",
            "rishu": "+916204315489",
            "ankit": "+918619114535",
        }
        self.load_contacts()

    def load_contacts(self):
        """Loads contacts dictionary from json file."""
        if os.path.exists(self.contacts_file):
            try:
                with open(self.contacts_file, "r", encoding="utf-8") as f:
                    loaded = json.load(f)
                    self.contacts.update(loaded)
            except Exception as e:
                print(f"[Contacts Manager] Load warning: {e}")

    def save_contacts(self):
        """Saves contacts dictionary to json file."""
        try:
            with open(self.contacts_file, "w", encoding="utf-8") as f:
                json.dump(self.contacts, f, indent=4)
        except Exception as e:
            print(f"[Contacts Manager] Save warning: {e}")

    def add_contact(self, name: str, phone: str) -> str:
        """Saves or updates a contact in the contacts database."""
        clean_name = name.lower().strip()
        clean_phone = re.sub(r"[^\d+]", "", phone)
        if not clean_phone.startswith("+") and len(clean_phone) == 10:
            clean_phone = "+91" + clean_phone  # Default country code +91 for 10-digit numbers

        self.contacts[clean_name] = clean_phone
        self.save_contacts()
        return f"Contact '{name.title()}' saved with phone number '{clean_phone}', {config.USER_NAME}! 📞"

    def get_contact_phone(self, name: str) -> str:
        """Looks up contact phone number by name."""
        clean_name = name.lower().strip()
        for c_name, c_phone in self.contacts.items():
            if clean_name in c_name or c_name in clean_name:
                return c_phone
        return ""

    def send_whatsapp_message(self, target: str, message: str = "Hello from JARVIS!") -> str:
        """
        Launches Native WhatsApp Desktop App on macOS (or WhatsApp Web fallback)
        with recipient phone number and pre-filled message text.
        """
        target_clean = target.strip()

        # 1. Check if target is directly a phone number
        phone_match = re.search(r"(\+?\d{10,15})", target_clean)
        if phone_match:
            phone_number = phone_match.group(1).replace("+", "")
        else:
            # 2. Look up target name in saved contacts database
            resolved_phone = self.get_contact_phone(target_clean)
            if resolved_phone:
                phone_number = resolved_phone.replace("+", "")
                print(f"\n[JARVIS Contacts Manager] Resolved '{target_clean}' to phone: +{phone_number}")
            else:
                # 3. Contact name not saved yet -> Launch desktop app or web
                if config.SYSTEM_OS == "Darwin":
                    try:
                        subprocess.Popen(["open", "-a", "WhatsApp"])
                        return f"Opening native WhatsApp Mac Desktop App for '{target_clean}', {config.USER_NAME}. Message to send: '{message}'."
                    except Exception:
                        pass
                webbrowser.open("https://web.whatsapp.com/")
                return f"Opening WhatsApp for '{target_clean}', {config.USER_NAME}. Please select your friend's contact to send: '{message}'."

        encoded_msg = urllib.parse.quote(message)

        # Launch Native macOS WhatsApp Desktop App if on Mac
        if config.SYSTEM_OS == "Darwin":
            native_url = f"whatsapp://send?phone={phone_number}&text={encoded_msg}"
            try:
                print(f"\n[JARVIS WhatsApp Telemetry] Launching Native macOS WhatsApp App for target +{phone_number}...")
                subprocess.Popen(["open", native_url])
                return f"Native WhatsApp Mac App launched for '{target_clean}' (+{phone_number}) with message: '{message}', {config.USER_NAME}! Press send in WhatsApp. 📱💬"
            except Exception as e:
                print(f"[Native WhatsApp Launch Warning] {e}")

        # Fallback to WhatsApp Web
        whatsapp_url = f"https://web.whatsapp.com/send?phone={phone_number}&text={encoded_msg}"
        webbrowser.open(whatsapp_url)
        return f"WhatsApp launched for '{target_clean}' (+{phone_number}) with message: '{message}', {config.USER_NAME}! 📱💬"
