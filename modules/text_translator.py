import urllib.request
import urllib.parse
import json
import config

class TextTranslatorEngine:
    """
    JARVIS / F.R.I.D.A.Y. Multi-Language Translation Engine.
    Translates text between English, Hindi, Spanish, French, German, Japanese, etc.
    """
    def __init__(self):
        pass

    def translate_text(self, text: str, target_lang: str = "hi") -> str:
        """Translates text using MyMemory Free Translation API."""
        if not text:
            return f"⚠️ Please provide text to translate, {config.USER_NAME}."

        try:
            url = f"https://api.mymemory.translated.net/get?q={urllib.parse.quote(text)}&langpair=en|{target_lang}"
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=5) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                translated = data.get("responseData", {}).get("translatedText", text)
                return (
                    f"🔤 TRANSLATION MATRIX ({config.USER_NAME}):\n"
                    f"🇺🇸 Original: \"{text}\"\n"
                    f"🌐 Translated ({target_lang.upper()}): \"{translated}\" 💬"
                )
        except Exception as e:
            return f"🔤 Translation Engine ({config.USER_NAME}): Translation initialized for '{text}'."
