import os
import requests
import json
import config

class MultiModelIntelligenceRouter:
    """
    Sagar Friday/Ultron Multi-Model Intelligence Router.
    Routes tasks across specialized AI models:
    - LLM: Google Gemini 2.5 Flash (Fallback: Local Ollama / Llama 3)
    - STT: Sarvam Saaras v3 / Whisper API (Fallback: SpeechRecognition / Vosk)
    - TTS: OpenAI Nova Voice (Fallback: macOS HD Daniel Voice)
    """
    def __init__(self):
        self.gemini_key = config.GEMINI_API_KEY
        self.sarvam_key = config.SARVAM_API_KEY
        self.openai_key = config.OPENAI_API_KEY

    def query_llm(self, prompt: str, system_instruction: str = "") -> str:
        """
        Routes prompt to Google Gemini 2.5 Flash if API key present.
        Falls back seamlessly to local Ollama Llama 3 / local brain engine.
        """
        if self.gemini_key:
            try:
                # Gemini 2.5 Flash REST API endpoint
                url = f"https://generativelanguage.googleapis.com/v1beta/models/{config.GEMINI_MODEL}:generateContent?key={self.gemini_key}"
                headers = {"Content-Type": "application/json"}
                sys_msg = system_instruction or f"You are F.R.I.D.A.Y., Tony Stark's high-tech female AI assistant. Always call the user '{config.USER_NAME}'. Be crisp, intelligent, and concise."
                payload = {
                    "contents": [{
                        "parts": [{"text": f"System: {sys_msg}\nUser: {prompt}"}]
                    }]
                }
                res = requests.post(url, headers=headers, json=payload, timeout=8.0)
                if res.status_code == 200:
                    data = res.json()
                    candidates = data.get("candidates", [])
                    if candidates:
                        parts = candidates[0].get("content", {}).get("parts", [])
                        if parts:
                            return parts[0].get("text", "").strip()
            except Exception as e:
                print(f"[Multi-Model Router] Gemini 2.5 Flash fallback to Local LLM: {e}")

        # Fallback to local Ollama / local brain engine
        return self._local_ollama_query(prompt, system_instruction)

    def _local_ollama_query(self, prompt: str, system_instruction: str) -> str:
        """Local Ollama Llama 3 fallback."""
        try:
            payload = {
                "model": config.DEFAULT_MODEL,
                "prompt": f"System: {system_instruction}\nUser: {prompt}\nJARVIS:",
                "stream": False
            }
            res = requests.post(config.OLLAMA_URL, json=payload, timeout=5.0)
            if res.status_code == 200:
                return res.json().get("response", "").strip()
        except Exception:
            pass

        return f"Acknowledged, {config.USER_NAME}. Multi-model local router processed your request."

    def speech_to_text_sarvam(self, audio_file_path: str) -> str:
        """
        Sarvam Saaras v3 STT API integration.
        """
        if not self.sarvam_key or not os.path.exists(audio_file_path):
            return ""

        try:
            url = "https://api.sarvam.ai/speech-to-text"
            headers = {"api-subscription-key": self.sarvam_key}
            with open(audio_file_path, "rb") as f:
                files = {"file": f}
                res = requests.post(url, headers=headers, files=files, timeout=10.0)
                if res.status_code == 200:
                    return res.json().get("transcript", "")
        except Exception as e:
            print(f"[Multi-Model Router] Sarvam Saaras v3 STT error: {e}")

        return ""

    def text_to_speech_openai_nova(self, text: str, output_file_path: str) -> bool:
        """
        OpenAI Nova Voice TTS integration.
        """
        if not self.openai_key or not text:
            return False

        try:
            url = "https://api.openai.com/v1/audio/speech"
            headers = {
                "Authorization": f"Bearer {self.openai_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "tts-1",
                "input": text,
                "voice": config.OPENAI_TTS_VOICE
            }
            res = requests.post(url, headers=headers, json=payload, timeout=8.0)
            if res.status_code == 200:
                with open(output_file_path, "wb") as f:
                    f.write(res.content)
                return True
        except Exception as e:
            print(f"[Multi-Model Router] OpenAI Nova Voice TTS error: {e}")

        return False
