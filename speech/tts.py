import os
import re
import sys
import time
import hashlib
import threading
import subprocess
import config

try:
    import edge_tts
    import asyncio
    EDGE_TTS_AVAILABLE = True
except ImportError:
    EDGE_TTS_AVAILABLE = False

try:
    from elevenlabs.client import ElevenLabs
    ELEVENLABS_AVAILABLE = True
except ImportError:
    ELEVENLABS_AVAILABLE = False

class TextToSpeechEngine:
    """
    Ultra-HD Studio Quality AI Voice Synthesizer for F.R.I.D.A.Y.
    - Integrated with ElevenLabs API for human-grade voice synthesis.
    - Features High-Definition Neural AI Female Voice Engine (en-US-AvaNeural / en-GB-SoniaNeural).
    - Flawless text normalization (filters emojis, tech brackets, and markdown for 100% human-like delivery).
    - Zero robotic stuttering or cheap mechanical sounds!
    """
    def __init__(self, voice_name: str = "en-US-AvaNeural"):
        self.voice_name = voice_name
        self.cache_dir = os.path.join(config.DATA_DIR, "tts_cache")
        os.makedirs(self.cache_dir, exist_ok=True)
        self.lock = threading.Lock()

        # ElevenLabs Client Setup (Uses ELEVENLABS_API_KEY from env or config if set)
        self.elevenlabs_api_key = getattr(config, "ELEVENLABS_API_KEY", os.getenv("ELEVENLABS_API_KEY", ""))
        self.elevenlabs_client = None
        if ELEVENLABS_AVAILABLE and self.elevenlabs_api_key:
            try:
                self.elevenlabs_client = ElevenLabs(api_key=self.elevenlabs_api_key)
            except Exception as e:
                print(f"[ElevenLabs Init Warning] {e}")

    def clean_text_for_speech(self, text: str) -> str:
        """Flawless text normalization for natural human-like AI pronunciation."""
        if not text:
            return ""

        # Remove persona tag prefixes like [F.R.I.D.A.Y.]: or [J.A.R.V.I.S.]:
        clean = re.sub(r"^\[.*?\]:\s*", "", text)

        # Smooth acronym pronunciation
        clean = re.sub(r"F\.R\.I\.D\.A\.Y\.?", "Friday", clean, flags=re.IGNORECASE)
        clean = re.sub(r"J\.A\.R\.V\.I\.S\.?", "Jarvis", clean, flags=re.IGNORECASE)
        clean = re.sub(r"E\.D\.I\.T\.H\.?", "Edith", clean, flags=re.IGNORECASE)

        # Ensure respectful address
        clean = re.sub(r"\bSir\b", "Boss", clean)

        # Clean URLs & code blocks
        clean = re.sub(r"https?://\S+", "web link", clean)

        # Remove markdown & technical characters
        clean = re.sub(r"[*_`#~^|\[\]{}<>/\\+=@$]", " ", clean)

        # Remove emojis & non-ASCII characters
        clean = clean.encode("ascii", "ignore").decode("ascii")

        # Trim excess whitespace
        clean = re.sub(r"\s+", " ", clean).strip()
        return clean

    def speak_elevenlabs(self, text: str) -> bool:
        """Synthesizes speech using ElevenLabs Ultra-Realistic AI Voice API."""
        if not self.elevenlabs_client:
            return False

        try:
            audio = self.elevenlabs_client.generate(
                text=text,
                voice="Rachel",  # Warm & natural female voice
                model="eleven_monolingual_v1"
            )
            text_hash = hashlib.md5(text.encode('utf-8')).hexdigest()[:10]
            file_path = os.path.join(self.cache_dir, f"eleven_{text_hash}.mp3")

            with open(file_path, "wb") as f:
                for chunk in audio:
                    f.write(chunk)

            if config.SYSTEM_OS == "Darwin":
                subprocess.run(["afplay", file_path], check=False)
            return True
        except Exception as e:
            print(f"[ElevenLabs API Notice]: {e}")
            return False

    def speak_edge_neural(self, text: str) -> bool:
        """Synthesizes speech using Studio-Grade Neural AI Female Voice (en-US-AvaNeural)."""
        if not EDGE_TTS_AVAILABLE:
            return False

        try:
            text_hash = hashlib.md5(text.encode('utf-8')).hexdigest()[:10]
            file_path = os.path.join(self.cache_dir, f"neural_{text_hash}.mp3")

            if not os.path.exists(file_path) or os.path.getsize(file_path) < 1000:
                communicate = edge_tts.Communicate(text, self.voice_name)
                asyncio.run(communicate.save(file_path))

            if config.SYSTEM_OS == "Darwin" and os.path.exists(file_path):
                subprocess.run(["afplay", file_path], check=False)
                return True
        except Exception as e:
            print(f"[Neural TTS Notice]: {e}")
        return False

    def speak(self, text: str, async_mode: bool = True):
        """Synthesizes studio-quality natural AI voice output."""
        if not text:
            return

        clean_text = self.clean_text_for_speech(text)
        if not clean_text:
            return

        def _run_speak():
            with self.lock:
                # 1. Try ElevenLabs API first if API key configured
                if self.speak_elevenlabs(clean_text):
                    return

                # 2. Try Studio-Grade Neural AI Voice (AvaNeural / SoniaNeural)
                if self.speak_edge_neural(clean_text):
                    return

                # 3. Fallback to macOS native high-definition voice ('say -v Karen')
                if config.SYSTEM_OS == "Darwin":
                    try:
                        subprocess.run(["say", "-v", "Karen", "-r", "165", clean_text], check=False)
                    except Exception:
                        pass

        if async_mode:
            t = threading.Thread(target=_run_speak, daemon=True)
            t.start()
        else:
            _run_speak()
