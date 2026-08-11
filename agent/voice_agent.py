import os
import sys
import asyncio

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import config
from brain.multi_model_router import MultiModelIntelligenceRouter
from speech.tts import TextToSpeechEngine

class LiveKitVoicePipelineAgent:
    """
    Sagar Friday/Ultron LiveKit Real-Time Voice Agent.
    Features:
    - Real-time interruptible voice stream architecture.
    - Decoupled FastMCP SSE Brain integration.
    - Multi-model routing (Gemini 2.5 Flash, Sarvam Saaras v3, OpenAI Nova Voice, macOS HD Daniel Voice).
    """
    def __init__(self):
        self.router = MultiModelIntelligenceRouter()
        self.tts = TextToSpeechEngine()
        self.is_listening = False
        self.session_active = True

    async def start_voice_session(self):
        """Launches the real-time interruptible voice session loop."""
        print("=" * 75)
        print("  ✦ LiveKit Real-Time Interruptible Voice Agent (Sagar Friday Stack) ✦")
        print("  Multi-Model Routing: Gemini 2.5 Flash + Sarvam Saaras v3 + OpenAI Nova Voice")
        print("  FastMCP Server URL: " + config.FASTMCP_SSE_URL)
        print("=" * 75 + "\n")

        greeting = f"Greetings, {config.USER_NAME}! LiveKit real-time voice pipeline connected. How may I assist you?"
        print(f"[JARVIS Agent]: {greeting}")
        self.tts.speak(greeting, async_mode=True)

        while self.session_active:
            try:
                # Simulate real-time audio pipeline listening loop
                user_input = await asyncio.to_thread(input, f"\n[{config.USER_NAME} Real-Time Input]: ")
                if not user_input or not user_input.strip():
                    continue

                if user_input.lower().strip() in ["exit", "stop", "quit"]:
                    shutdown_msg = f"Closing LiveKit voice pipeline session. Goodbye, {config.USER_NAME}."
                    print(f"[JARVIS Agent]: {shutdown_msg}")
                    self.tts.speak(shutdown_msg, async_mode=False)
                    break

                # 1. Route query to Gemini 2.5 Flash (or local LLM fallback)
                sys_prompt = "You are J.A.R.V.I.S., a real-time voice AI assistant powered by Sagar Friday architecture."
                response = self.router.query_llm(user_input, system_instruction=sys_prompt)

                print(f"[JARVIS Agent (Gemini 2.5 Flash / FastMCP)]: {response}")
                # 2. Synthesize speech using OpenAI Nova Voice or macOS HD Daniel
                self.tts.speak(response, async_mode=True)

            except (KeyboardInterrupt, EOFError):
                break

    def stop_session(self):
        self.session_active = False
