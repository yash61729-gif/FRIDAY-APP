from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import subprocess
import psutil

from main import JarvisAssistant


# ============================================================
# START YOUR REAL FRIDAY ENGINE
# ============================================================

friday = JarvisAssistant()


# ============================================================
# WEB API
# ============================================================

app = FastAPI(title="FRIDAY Web API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# REQUEST MODELS
# ============================================================

class Message(BaseModel):
    message: str


class VoiceRequest(BaseModel):
    action: str
    text: str | None = None


# ============================================================
# STATUS
# ============================================================

@app.get("/api/status")
def status():

    try:
        ollama = friday.brain.check_ollama_connection()
    except Exception:
        ollama = False

    return {
        "success": True,
        "online": True,
        "assistant": "F.R.I.D.A.Y.",
        "version": "5.5",
        "brain": True,
        "commands": True,
        "voice": True,
        "ollama": "online" if ollama else "offline"
    }


# ============================================================
# CHAT
# ============================================================

@app.post("/api/chat")
def chat(body: Message):

    text = body.message.strip()

    if not text:
        return {
            "success": False,
            "response": "I didn't receive a command."
        }

    try:

        # Use the SAME parser and SAME modules
        intent_data = friday.parser.parse(text)

        if isinstance(intent_data, dict):

            intent = intent_data.get("intent")
            args = intent_data.get("args", {})

            if intent:

                # Let the REAL FRIDAY command dispatcher handle it.
                result = friday.execute_intent(intent, args)

                if result is not None:
                    return {
                        "success": True,
                        "response": str(result),
                        "source": "command"
                    }

        # Normal conversation through your existing brain
        response = friday.brain.generate_response(text)

        return {
            "success": True,
            "response": str(response),
            "source": "brain"
        }

    except Exception as exc:

        return {
            "success": False,
            "response": "FRIDAY encountered an error.",
            "error": str(exc)
        }


# ============================================================
# COMMAND
# ============================================================

@app.post("/api/command")
def command(body: Message):

    return chat(body)


# ============================================================
# VOICE
# ============================================================

@app.post("/api/voice")
def voice(body: VoiceRequest):

    try:

        if body.action == "speak":

            if not body.text:
                return {
                    "status": "error",
                    "error": "No text supplied."
                }

            friday.tts.speak(
                body.text,
                async_mode=True
            )

            return {
                "status": "ok"
            }


        if body.action == "listen":

            text = friday.stt.listen()

            return {
                "status": "ok",
                "text": text
            }


        if body.action == "stop":

            subprocess.run(
                ["killall", "say"],
                check=False
            )

            return {
                "status": "ok"
            }


        return {
            "status": "error",
            "error": "Unknown voice action."
        }

    except Exception as exc:

        return {
            "status": "error",
            "error": str(exc)
        }


# ============================================================
# BATTERY
# ============================================================

@app.get("/api/battery")
def battery():

    try:

        result = subprocess.run(
            ["pmset", "-g", "batt"],
            capture_output=True,
            text=True
        )

        output = result.stdout.strip()

        import re

        match = re.search(r"(\d+)%", output)

        level = int(match.group(1)) if match else 0

        return {
            "level": level,
            "charging": (
                "AC Power" in output
                or "charged" in output.lower()
            ),
            "battery": output
        }

    except Exception as exc:

        return {
            "level": 0,
            "charging": False,
            "error": str(exc)
        }


# ============================================================
# SYSTEM
# ============================================================

@app.get("/api/system")
def system():

    return {
        "cpu": round(psutil.cpu_percent(interval=0.2)),
        "memory": round(psutil.virtual_memory().percent),
        "status": "online",
        "backend": "online"
    }
