import math
import re
import config

class AccountSecurityAuditorEngine:
    """
    JARVIS / F.R.I.D.A.Y. Ethical Cybersecurity & Account Defense Auditor.
    Provides educational password strength auditing, 2FA checklist, and account security defense protocols.
    """
    def __init__(self):
        pass

    def audit_password_strength(self, password: str) -> str:
        """Audits password complexity, entropy bits, and estimated crack difficulty."""
        if not password:
            return f"⚠️ Please provide a password to audit, {config.USER_NAME}."

        length = len(password)
        has_lower = bool(re.search(r'[a-z]', password))
        has_upper = bool(re.search(r'[A-Z]', password))
        has_digits = bool(re.search(r'\d', password))
        has_symbols = bool(re.search(r'[^a-zA-Z0-9]', password))

        charset_size = 0
        if has_lower: charset_size += 26
        if has_upper: charset_size += 26
        if has_digits: charset_size += 10
        if has_symbols: charset_size += 32

        if charset_size == 0:
            charset_size = 1

        entropy = length * math.log2(charset_size)

        if entropy < 40:
            rating = "🔴 WEAK (Vulnerable to brute-force attack in seconds)"
        elif entropy < 65:
            rating = "🟡 MODERATE (Requires multi-character expansion)"
        elif entropy < 80:
            rating = "🟢 STRONG (Resistant to dictionary attacks)"
        else:
            rating = "🛡️ MILITARY-GRADE (Stark Arc-Reactor Level Security)"

        return (
            f"🔐 PASSWORD SECURITY AUDIT ({config.USER_NAME}):\n"
            f"📏 Length: {length} characters\n"
            f"🔣 Character Set Diversity: {charset_size} unique symbols\n"
            f"⚡ Entropy Rating: {entropy:.1f} bits\n"
            f"🛡️ Security Level: {rating}"
        )

    def get_account_defense_guide(self) -> str:
        """Returns educational checklist for securing personal accounts."""
        return (
            f"🛡️ STARK ACCOUNT SECURITY & DEFENSE CHECKLIST ({config.USER_NAME}):\n"
            f"1. 🔑 Enable Two-Factor Authentication (2FA) via Authenticator App (Google/Duo).\n"
            f"2. 🔒 Set a 16+ Character Passphrase with Numbers & Symbols.\n"
            f"3. 📲 Save 8-Digit Offline Backup Recovery Codes in an Encrypted Vault.\n"
            f"4. 🚫 Never reuse passwords across multiple social accounts.\n"
            f"5. 📧 Verify Security Notification emails from official domains (@instagram.com)."
        )
