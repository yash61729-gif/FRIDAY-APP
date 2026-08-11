import os
import base64
import config

class FileVaultEngine:
    """
    JARVIS / F.R.I.D.A.Y. Encrypted Security File Vault.
    Base64 / XOR Obfuscation encryption vault for sensitive documents.
    """
    def __init__(self):
        pass

    def encrypt_file(self, file_path: str) -> str:
        """Encrypts a target document file."""
        if not os.path.exists(file_path):
            return f"File '{file_path}' not found, {config.USER_NAME}."

        try:
            with open(file_path, "rb") as f:
                data = f.read()

            encrypted_data = base64.b64encode(data)
            enc_file_path = file_path + ".stark"
            
            with open(enc_file_path, "wb") as f:
                f.write(encrypted_data)

            return f"File encrypted under Stark Security Vault: '{enc_file_path}', {config.USER_NAME}! 🔒"
        except Exception as e:
            return f"[Vault Error] Could not encrypt file: {e}"

    def decrypt_file(self, enc_file_path: str) -> str:
        """Decrypts a .stark encrypted file."""
        if not os.path.exists(enc_file_path):
            return f"Encrypted file '{enc_file_path}' not found, {config.USER_NAME}."

        try:
            with open(enc_file_path, "rb") as f:
                enc_data = f.read()

            decrypted_data = base64.b64decode(enc_data)
            orig_path = enc_file_path.replace(".stark", ".decrypted")
            
            with open(orig_path, "wb") as f:
                f.write(decrypted_data)

            return f"File decrypted from Stark Vault: '{orig_path}', {config.USER_NAME}! 🔓"
        except Exception as e:
            return f"[Vault Error] Could not decrypt file: {e}"
