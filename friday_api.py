from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import subprocess
import config

app = FastAPI(title="FRIDAY API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/api/status")
def status():
    return {
        "online": True,
        "assistant": config.ASSISTANT_NAME,
        "version": config.VERSION,
        "model": config.DEFAULT_MODEL,
    }

@app.get("/api/battery")
def battery():
    try:
        result = subprocess.run(
            ["pmset", "-g", "batt"],
            capture_output=True,
            text=True
        )

        output = result.stdout.strip()

        return {
            "battery": output
        }

    except Exception as e:
        return {
            "battery": "Unknown",
            "error": str(e)
        }

@app.post("/api/chat")
def chat(request: ChatRequest):
    message = request.message.lower().strip()

    # Real Mac battery command
    if "battery" in message or "charge" in message:
        try:
            result = subprocess.run(
                ["pmset", "-g", "batt"],
                capture_output=True,
                text=True
            )

            output = result.stdout.strip()

            return {
                "success": True,
                "response": output
            }

        except Exception as e:
            return {
                "success": False,
                "response": f"Could not read battery: {e}"
            }

    # Normal AI conversation
    try:
        from brain.local_llm import LocalBrainEngine

        brain = LocalBrainEngine()
        response = brain.generate_response(request.message)

        return {
            "success": True,
            "response": response
        }

    except Exception as e:
        return {
            "success": False,
            "response": "FRIDAY encountered an error.",
            "error": str(e)
        }

@app.post("/api/command")
def command(request: ChatRequest):
    return chat(request)
