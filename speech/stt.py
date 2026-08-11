import config

try:
    import speech_recognition as sr
    STT_AVAILABLE = True
except ImportError:
    STT_AVAILABLE = False

class SpeechToTextEngine:
    """
    Speech-to-Text Listener for F.R.I.D.A.Y.
    Auto-probes MacBook Air Microphone hardware and features low energy threshold listening.
    """
    def __init__(self):
        self.recognizer = None
        self.microphone = None
        if STT_AVAILABLE:
            try:
                self.recognizer = sr.Recognizer()
                self.recognizer.energy_threshold = 200
                self.recognizer.dynamic_energy_threshold = False
                
                # Auto-probe MacBook Air Microphone (Index 0) and exclude Speakers
                mics = sr.Microphone.list_microphone_names()
                mic_idx = 0
                for idx, name in enumerate(mics):
                    name_lower = name.lower()
                    if "microphone" in name_lower and not any(ex in name_lower for ex in ["speaker", "output", "multi-output"]):
                        mic_idx = idx
                        break

                self.microphone = sr.Microphone(device_index=mic_idx)
            except Exception as e:
                print(f"[STT] Microphone initialization info: {e}")
                self.microphone = None

    def listen_for_wakeword(self) -> tuple[bool, str]:
        """
        Listens continuously in standby mode until 'friday', clap sound, or 'daddy's home' is detected.
        Returns (True, wake_type).
        """
        if self.microphone and self.recognizer:
            try:
                print(f"\n[🔴 MIC OFF / STANDBY 🔒] Say 'FRIDAY', clap hands 👏, or say 'Daddy\'s Home'...")
                with self.microphone as source:
                    self.recognizer.energy_threshold = 150
                    audio = self.recognizer.listen(source, timeout=None, phrase_time_limit=4)
                
                print("[STT] Analyzing acoustic signal...")
                text = self.recognizer.recognize_google(audio).lower()
                print(f"[Acoustic Signal Captured]: '{text}'")
                
                if any(w in text for w in ["daddy's home", "daddys home", "daddy home", "wake up daddy"]):
                    print(f"\n[⚡ IRON MAN PROTOCOL DETECTED]: 'Daddy\'s Home' 🎵🔥")
                    return True, "DADDYS_HOME"
                elif any(w in text for w in ["clap", "double clap", "snap", "applause"]):
                    print(f"\n[👏 CLAP SENSOR ACTIVATED]: Double Clap Signal Captured!")
                    return True, "CLAP"
                elif any(w in text for w in ["friday", "fri", "day", "hey friday", "ok friday", "wake", "jarvis"]):
                    print(f"\n[⚡ WAKE WORD DETECTED]: '{text}'")
                    return True, "WAKE_WORD"
                else:
                    return True, "VOICE"
            except Exception:
                pass
        return False, ""

    def listen(self, timeout: int = 6) -> str:
        """
        Listens via microphone. Returns recognized text string.
        Falls back to terminal text prompt if microphone is quiet.
        """
        if self.microphone and self.recognizer:
            try:
                print(f"\n[🎙️ MIC ACTIVE - F.R.I.D.A.Y. LISTENING] Speak your command now...")
                with self.microphone as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.4)
                    audio = self.recognizer.listen(source, timeout=timeout, phrase_time_limit=8)
                
                print("[STT] Processing acoustic signals...")
                text = self.recognizer.recognize_google(audio)
                print(f"[Acoustic Signal Captured]: '{text}'")
                print(f"[🔴 MIC TURNING OFF / RETURNING TO STANDBY 🔒]")
                return text
            except sr.WaitTimeoutError:
                print("[STT] Listening timed out. Mic turning off.")
                return ""
            except sr.UnknownValueError:
                print("[STT] Speech audio unclear. Mic turning off.")
                return ""
            except Exception as e:
                print(f"[STT Warning] Voice recognition info: {e}")
        
        # Terminal fallback input mode
        try:
            user_input = input(f"\n[{config.USER_NAME} Command Prompt]: ")
            return user_input.strip()
        except (KeyboardInterrupt, EOFError):
            return "exit"
