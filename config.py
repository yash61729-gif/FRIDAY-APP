import os
import platform

# JARVIS General Settings
ASSISTANT_NAME = "F.R.I.D.A.Y."
USER_NAME = "Adarsh"
VERSION = "v5.5"

# Operating System
SYSTEM_OS = platform.system()  # 'Darwin' for macOS, 'Windows', 'Linux'

# Local Brain / LLM Settings (Zero API Key Fallback)
OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3"

# Multi-Model Intelligence Architecture Settings (Sagar Friday/Ultron Stack)
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

SARVAM_STT_MODEL = os.getenv("SARVAM_STT_MODEL", "saaras-v3")
SARVAM_API_KEY = os.getenv("SARVAM_API_KEY", "")

OPENAI_TTS_VOICE = os.getenv("OPENAI_TTS_VOICE", "nova")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# FastMCP Brain Server Settings (Decoupled SSE / STDIO Protocol)
FASTMCP_SERVER_NAME = "JARVIS_Friday_FastMCP_Brain"
FASTMCP_HOST = "127.0.0.1"
FASTMCP_PORT = 8000
FASTMCP_SSE_URL = f"http://{FASTMCP_HOST}:{FASTMCP_PORT}/sse"

# Voice & Audio Settings
SPEECH_RATE = 190  # Speech speed in words per minute
SPEECH_VOLUME = 0.9  # 0.0 to 1.0
PREFER_VOICE_OUTPUT = True
DEFAULT_INPUT_MODE = "text"  # "voice" or "text"

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
MEMORY_FILE = os.path.join(DATA_DIR, "memory.json")
NOTES_FILE = os.path.join(DATA_DIR, "notes.txt")
SCREENSHOTS_DIR = os.path.join(DATA_DIR, "screenshots")
CAMERA_DIR = os.path.join(DATA_DIR, "camera")

# Ensure required directories exist
for folder in [DATA_DIR, SCREENSHOTS_DIR, CAMERA_DIR]:
    os.makedirs(folder, exist_ok=True)
