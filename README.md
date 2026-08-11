# J.A.R.V.I.S. Automated AI System (PyCharm Edition)
### Tony Stark AI Assistant — 100% Free, Offline, Zero API Key Required

J.A.R.V.I.S. (Just A Rather Very Intelligent System) is a complete, modular, Python-based automated AI assistant designed to run seamlessly inside PyCharm.

---

## 🌟 Key Features

1. **Zero API Key Local Brain**:
   - Integrated with local LLMs via **Ollama** (e.g. `llama3`, `phi3`, `mistral`).
   - Includes a built-in offline NLP/Regex Intent Engine that works instantly out-of-the-box without needing any local server running!
2. **Offline Speech Engine**:
   - **Speech-to-Text (STT)**: Microphone speech listener (`speech_recognition`) with automatic fallback to PyCharm terminal prompt.
   - **Text-to-Speech (TTS)**: Offline voice synthesizer (`pyttsx3`) with customizable speech rate and volume.
3. **Stark Industries HUD Interfaces**:
   - **Terminal HUD**: Rich, glowing terminal interface powered by `rich` with live CPU, RAM, Disk, and Battery meters.
   - **GUI HUD**: Futuristic Tkinter visual window dashboard.
4. **System Control & Automation**:
   - Master system volume adjustment (mute, unmute, volume up/down).
   - Application Launcher (PyCharm, Google Chrome, Terminal, Calculator, Notepad).
   - Desktop Screenshot capture (`data/screenshots/`).
   - System hardware metrics monitor.
5. **Productivity & Utilities**:
   - Background Countdown Timers & Alarms.
   - Safe Mathematical Calculator (supports math functions `sqrt`, `pow`, `sin`, `cos`, etc.).
   - Notes & Todo Notepad Manager (`data/notes.txt`).
6. **Web & Free Telemetry Information**:
   - DuckDuckGo web search scraper (zero API key).
   - Wikipedia search API reader.
   - Live Weather parser (wttr.in feed).
   - BBC World RSS News reader.
7. **Computer Vision Module**:
   - OpenCV camera frame snapshot taker (`data/camera/`).
   - Haar Cascade face detection scanner.

---

## 📁 PyCharm Project Structure

```
jarvis_ai/
├── main.py                     # Entry point (Run this in PyCharm)
├── config.py                   # System configuration & preferences
├── requirements.txt            # Python dependencies
├── README.md                   # PyCharm setup guide
├── brain/
│   ├── __init__.py
│   ├── local_llm.py            # Local Ollama connector & offline fallback generator
│   ├── intent_parser.py        # Intent classifier & command parsing
│   └── memory.py               # Persistent JSON memory store
├── speech/
│   ├── __init__.py
│   ├── tts.py                  # Offline Text-to-Speech engine
│   └── stt.py                  # Speech-to-Text listener & input fallback
├── modules/
│   ├── __init__.py
│   ├── system_control.py       # Hardware, volume, application launcher, screenshots
│   ├── utilities.py            # Timers, calculator, notes, time/date
│   ├── web_automation.py       # DuckDuckGo search, Wikipedia, browser automation
│   ├── news_weather.py         # RSS news & free weather parser
│   └── vision.py               # OpenCV camera photo capture & face detection
└── ui/
    ├── __init__.py
    ├── terminal_hud.py         # Rich Stark Industries terminal dashboard
    └── gui_hud.py              # Tkinter futuristic HUD monitor
```

---

## 🚀 How to Run in PyCharm

### Step 1: Open Project in PyCharm
1. Open PyCharm.
2. Select **File -> Open...**
3. Navigate to: `/Users/shristy/.gemini/antigravity/scratch/jarvis_ai` and click **OK**.

### Step 2: Create Virtual Environment & Install Dependencies
1. Open the PyCharm Terminal tab (at the bottom of PyCharm window).
2. Create and activate virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate    # On macOS / Linux
   # venv\Scripts\activate     # On Windows
   ```
3. Install project dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Step 3: Launch JARVIS
Run the main script directly from PyCharm:
```bash
python main.py
```
Or right-click `main.py` in PyCharm Project Explorer and click **Run 'main'**.

---

## 🎙️ Supported Commands & Directives

You can type or speak commands such as:

| Category | Example Commands |
| :--- | :--- |
| **System Controls** | `open pycharm`, `open chrome`, `open calculator` |
| **Volume Control** | `volume up`, `volume down`, `mute volume`, `unmute` |
| **System Diagnostics**| `system stats`, `cpu usage`, `battery status` |
| **Utilities** | `take screenshot`, `camera snap`, `detect face` |
| **Time & Date** | `what time is it`, `what date is today` |
| **Calculator** | `calculate 25 * 4`, `compute sqrt(144)` |
| **Notes** | `note remember to finish code review`, `read notes` |
| **Web & Info** | `who is Tony Stark`, `search quantum computing` |
| **Weather & News** | `weather in New York`, `news` |
| **Timers** | `timer 30 seconds`, `remind me in 5 minutes` |
| **Input Modes** | `switch to voice`, `switch to text` |
| **Exit** | `exit`, `quit`, `goodbye` |

---

## ⚙️ Optional Local LLM Integration (Ollama)

JARVIS runs **100% offline out-of-the-box** using its intelligent built-in intent engine. 

If you wish to enhance JARVIS with a full conversational LLM locally (still zero cost/API key):
1. Install [Ollama](https://ollama.com).
2. Run any model in your terminal:
   ```bash
   ollama run llama3
   ```
3. JARVIS will automatically detect Ollama running on `http://localhost:11434` and upgrade to full generative AI conversations!
