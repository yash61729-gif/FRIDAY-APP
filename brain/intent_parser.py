import re

class IntentParser:
    """
    NLP & Regex Intent Classifier for J.A.R.V.I.S.
    Extracts commands and arguments instantly from user text/speech.
    """
    def __init__(self):
        pass

    def parse(self, text: str) -> dict:
        """
        Parses text input into intent dictionary:
        {
            "intent": "<INTENT_NAME>",
            "args": { ... },
            "raw": text
        }
        """
        raw = text.strip()
        t = raw.lower()

        # Help / Capabilities Intent
        if any(kw in t for kw in ["help", "what can you do", "show commands", "features", "abilities", "show help", "commands list", "what do you do"]):
            return {"intent": "SHOW_HELP", "args": {}, "raw": raw}

        # 0. Background Music Shuffling & Next Song Commands
        if any(kw in t for kw in ["shuffle music", "next song", "change song", "shuffle song", "switch song", "next track"]):
            return {"intent": "SHUFFLE_MUSIC", "args": {}, "raw": raw}

        # 0. Auto-Typer & Browser Voice Type Commands
        if any(kw in t for kw in ["open browser and type", "type in browser", "browser type", "search browser"]):
            query = re.sub(r".*?(open browser and type|type in browser|browser type|search browser)( for me)?\s*", "", raw, flags=re.IGNORECASE)
            return {"intent": "BROWSER_TYPE", "args": {"query": query}, "raw": raw}

        if any(kw in t for kw in ["type for me", "auto type", "type text"]):
            text_to_type = re.sub(r".*?(type for me|auto type|type text)\s*", "", raw, flags=re.IGNORECASE)
            return {"intent": "AUTO_TYPE", "args": {"text": text_to_type}, "raw": raw}

        # 0. Stark Focus Mode (Sailor Song & Distraction Purge)
        if any(kw in t for kw in ["focus mode", "activate focus mode", "study focus", "sailor song"]):
            return {"intent": "FOCUS_MODE", "args": {}, "raw": raw}

        # --- 6 COOL SYSTEM WORK MODES ---
        if any(kw in t for kw in ["activate gamer mode", "gamer mode", "gaming mode"]):
            return {"intent": "GAMER_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["activate creator mode", "creator mode", "youtube creator mode"]):
            return {"intent": "CREATOR_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["activate crunch mode", "crunch mode", "board exam crunch mode", "study crunch"]):
            return {"intent": "CRUNCH_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["activate night mode", "night mode", "cyberpunk night mode"]):
            return {"intent": "NIGHT_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["activate stealth mode", "stealth mode", "ghost mode"]):
            return {"intent": "STEALTH_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["activate overlord mode", "overlord mode", "overlord master mode"]):
            return {"intent": "OVERLORD_MODE", "args": {}, "raw": raw}

        # 0. Motion Sensor & Terminal VFX Animations
        if any(kw in t for kw in ["motion sensor", "scan motion", "wave hand", "detect motion"]):
            return {"intent": "MOTION_SENSOR", "args": {}, "raw": raw}

        if any(kw in t for kw in ["terminal vfx", "play vfx", "nanotech vfx", "vfx animation", "cool animation"]):
            return {"intent": "PLAY_VFX", "args": {}, "raw": raw}

        # --- CLASS 10 BOARD EXAM ACADEMIC SUITE ---
        if any(kw in t for kw in ["class 10 math", "10th math", "math formulas 10", "class 10 mathematics"]):
            return {"intent": "CLASS10_MATH", "args": {}, "raw": raw}

        if any(kw in t for kw in ["class 10 science", "10th science", "science revision 10"]):
            return {"intent": "CLASS10_SCIENCE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["board exam tips", "board tips", "10th board strategy", "how to score in boards"]):
            return {"intent": "BOARD_TIPS", "args": {}, "raw": raw}

        if any(kw in t for kw in ["class 10 pyqs", "10th pyqs", "class 10 questions", "board pyqs"]):
            return {"intent": "CLASS10_PYQS", "args": {}, "raw": raw}

        # --- 6 HIGHLY PRACTICAL USEFUL TOOLS FOR ADARSH ---
        if any(kw in t for kw in ["organize desktop", "clean desktop", "organize downloads", "clean downloads", "organize folder"]):
            return {"intent": "ORGANIZE_DESKTOP", "args": {}, "raw": raw}

        if any(kw in t for kw in ["clean mac", "clean junk", "free storage", "purge cache", "mac cleaner"]):
            return {"intent": "CLEAN_MAC_JUNK", "args": {}, "raw": raw}

        if any(kw in t for kw in ["compress video", "shrink video", "small video"]):
            return {"intent": "COMPRESS_VIDEO", "args": {}, "raw": raw}

        if any(kw in t for kw in ["extract audio", "video to mp3", "rip audio"]):
            return {"intent": "EXTRACT_AUDIO", "args": {}, "raw": raw}

        if any(kw in t for kw in ["summarize text", "homework points", "key points"]):
            return {"intent": "SUMMARIZE_TEXT", "args": {}, "raw": raw}

        if any(kw in t for kw in ["test ping", "wifi speed", "check ping", "ping test"]):
            return {"intent": "TEST_PING", "args": {}, "raw": raw}

        # --- 25 NEW SUPERPOWER FEATURES ---
        # 1-5 Space & Stark Telemetry
        if any(kw in t for kw in ["solar flare", "solar weather", "planetary weather"]):
            return {"intent": "SOLAR_FLARE", "args": {}, "raw": raw}
        if any(kw in t for kw in ["quantum cipher", "encrypt file", "quantum encrypt"]):
            return {"intent": "QUANTUM_CIPHER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["neural diagnostics", "synapse check", "brain status"]):
            return {"intent": "NEURAL_DIAGNOSTICS", "args": {}, "raw": raw}
        if any(kw in t for kw in ["veronica orbit", "veronica satellite", "veronica status"]):
            return {"intent": "VERONICA_ORBIT", "args": {}, "raw": raw}
        if any(kw in t for kw in ["arc overload", "overload protocol", "energy discharge"]):
            return {"intent": "ARC_OVERLOAD", "args": {}, "raw": raw}

        # 6-10 AI Video & Media Master
        if any(kw in t for kw in ["shorts script", "reel script", "script generator"]):
            return {"intent": "SHORT_SCRIPT", "args": {}, "raw": raw}
        if any(kw in t for kw in ["color lut", "lut ideas", "color grading"]):
            return {"intent": "COLOR_LUT", "args": {}, "raw": raw}
        if any(kw in t for kw in ["sfx finder", "sound effects", "bgm matcher"]):
            return {"intent": "AUDIO_SFX_FINDER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["thumbnail prompt", "youtube thumbnail"]):
            return {"intent": "THUMBNAIL_PROMPT", "args": {}, "raw": raw}
        if any(kw in t for kw in ["video seo", "youtube tags", "video tags"]):
            return {"intent": "VIDEO_SEO", "args": {}, "raw": raw}

        # 11-15 Student & Productivity Master
        if any(kw in t for kw in ["study pomodoro", "study sprint", "focus sprint"]):
            return {"intent": "STUDY_POMODORO", "args": {}, "raw": raw}
        if any(kw in t for kw in ["exam quiz", "flashcard quiz", "quiz me"]):
            return {"intent": "EXAM_QUIZ", "args": {}, "raw": raw}
        if any(kw in t for kw in ["essay outline", "assignment outline", "essay helper"]):
            return {"intent": "ESSAY_OUTLINER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["physics formula", "math formula", "formula cheatsheet"]):
            return {"intent": "FORMULA_CHEATSHEET", "args": {}, "raw": raw}
        if any(kw in t for kw in ["daily goals", "my goals", "target tracker"]):
            return {"intent": "DAILY_GOALS", "args": {}, "raw": raw}

        # 16-20 Developer Superpowers
        if any(kw in t for kw in ["python snippet", "write python", "python helper"]):
            return {"intent": "PYTHON_SNIPPET", "args": {}, "raw": raw}
        if any(kw in t for kw in ["react component", "nextjs component", "react code"]):
            return {"intent": "REACT_COMPONENT", "args": {}, "raw": raw}
        if any(kw in t for kw in ["regex builder", "make regex", "regex pattern"]):
            return {"intent": "REGEX_BUILDER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["api tester", "check api", "http health"]):
            return {"intent": "API_TESTER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["git helper", "git cheatsheet", "git commands"]):
            return {"intent": "GIT_HELPER", "args": {}, "raw": raw}

        # 21-25 Tactical & Arcade Utilities
        if any(kw in t for kw in ["matrix rain", "digital rain", "matrix code"]):
            return {"intent": "CYBER_MATRIX_RAIN", "args": {}, "raw": raw}
        if any(kw in t for kw in ["scan ports", "port scanner", "network audit"]):
            return {"intent": "PORT_SCANNER", "args": {}, "raw": raw}
        if any(kw in t for kw in ["cpu turbo", "boost cpu", "flush ram"]):
            return {"intent": "CPU_TURBO", "args": {}, "raw": raw}
        if any(kw in t for kw in ["generate password", "strong password", "quantum password"]):
            return {"intent": "PASSWORD_GEN", "args": {}, "raw": raw}
        if any(kw in t for kw in ["morse code", "to morse", "morse text"]):
            return {"intent": "MORSE_CODE", "args": {}, "raw": raw}

        # 0. Stark Arc Reactor Visualizer
        if any(kw in t for kw in ["arc reactor", "show arc reactor", "reactor core", "power core"]):
            return {"intent": "ARC_REACTOR", "args": {}, "raw": raw}

        # 0. AI Video Editing & Reel Creator Helper
        if any(kw in t for kw in ["edit video", "video script", "reel ideas", "editing helper", "video helper"]):
            return {"intent": "VIDEO_EDITOR", "args": {}, "raw": raw}

        # 0. Optical Photo Capture & Screen Analysis
        if any(kw in t for kw in ["take my photo", "capture photo", "snap my picture", "take photo", "snap photo"]):
            return {"intent": "TAKE_PHOTO", "args": {}, "raw": raw}

        if any(kw in t for kw in ["analyze my screen", "analyze screen", "what is happening on my screen", "read my screen", "screen analysis", "what's on my screen", "whats on my screen", "scan my screen", "screen scan", "what do you see on screen", "describe my screen"]):
            return {"intent": "ANALYZE_SCREEN", "args": {}, "raw": raw}

        if any(kw in t for kw in ["analyze camera", "what do you see", "look at me", "scan camera", "camera analysis", "who do you see", "what's in front of you", "whats in front of you"]):
            return {"intent": "ANALYZE_CAMERA", "args": {}, "raw": raw}

        # 0. User Identity & Knowledge Profile
        if any(kw in t for kw in ["who am i", "what do you know about me", "tell me about me", "my profile", "do you know me"]):
            return {"intent": "GET_USER_PROFILE", "args": {}, "raw": raw}

        # 0. iPad Remote Access Web Portal
        if any(kw in t for kw in ["ipad access", "ipad portal", "ipad", "connect ipad", "remote portal", "ipad app"]):
            return {"intent": "IPAD_PORTAL", "args": {}, "raw": raw}

        # 0. JioHotstar Subscription Streaming
        if any(kw in t for kw in ["jio hotstar", "open hotstar", "launch hotstar", "hotstar movie", "hotstar"]):
            return {"intent": "HOTSTAR_MODE", "args": {}, "raw": raw}

        # 0. Interactive Movie Selection Prompt
        if any(kw in t for kw in ["i want to watch a movie", "watch a movie", "play a movie", "start a movie", "movie streaming"]):
            return {"intent": "ASK_WHICH_MOVIE", "args": {}, "raw": raw}

        # 0. Iron Man Stark Movie Mode
        if any(kw in t for kw in ["movie mode", "iron man movie", "stark movie", "play iron man", "watch iron man"]):
            return {"intent": "MOVIE_MODE", "args": {}, "raw": raw}

        # 0. Small Floating Desktop Stark HUD Widget
        if any(kw in t for kw in ["floating hud", "mini hud", "floating screen", "desktop widget", "small screen"]):
            return {"intent": "LAUNCH_FLOATING_HUD", "args": {}, "raw": raw}

        # 0. Stark House Party Protocol
        if any(kw in t for kw in ["house party protocol", "deploy suits", "house party"]):
            return {"intent": "HOUSE_PARTY", "args": {}, "raw": raw}

        # 0. Repulsor Targeting Lock
        if any(kw in t for kw in ["repulsor target", "lock target", "repulsor lock"]):
            tgt = t.replace("repulsor target", "").replace("lock target", "").strip()
            return {"intent": "REPULSOR_TARGET", "args": {"target": tgt}, "raw": raw}

        # 0. Satellite Veronica Telemetry
        if any(kw in t for kw in ["satellite status", "veronica protocol", "veronica status"]):
            return {"intent": "VERONICA_STATUS", "args": {}, "raw": raw}

        # 0. Tony Stark MCU Quotes
        if any(kw in t for kw in ["stark quote", "tony stark quote", "iron man quote"]):
            return {"intent": "STARK_QUOTE", "args": {}, "raw": raw}

        # 0. Sagar Builds Ultron Prime & 3D Orb UI
        if any(kw in t for kw in ["activate ultron", "ultron mode", "ultron orb", "ultron prime", "ultron"]):
            return {"intent": "ULTRON_MODE", "args": {}, "raw": raw}

        # 0. Mark LXXXV Nanotech Matrix
        if any(kw in t for kw in ["nanotech status", "armor health", "nanotech health"]):
            return {"intent": "NANOTECH_STATUS", "args": {}, "raw": raw}

        # 0. World Tech & Science RSS Feed Reader
        if any(kw in t for kw in ["read tech news", "tech news", "science news", "rss news"]):
            return {"intent": "READ_TECH_NEWS", "args": {}, "raw": raw}

        # 0. Hardware & Telemetry HUD Report
        if any(kw in t for kw in ["hardware telemetry", "system telemetry", "cpu usage", "ram usage"]):
            return {"intent": "HARDWARE_TELEMETRY", "args": {}, "raw": raw}

        # 0. Holographic Markdown Notes Engine
        if t.startswith("create note "):
            nt_title = re.sub(r"^create note\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "CREATE_NOTE", "args": {"title": nt_title}, "raw": raw}
        if any(kw in t for kw in ["list notes", "my notes", "show notes"]):
            return {"intent": "LIST_NOTES", "args": {}, "raw": raw}

        # 0. Advanced Math & Scientific Calculator
        if t.startswith("calculate ") or t.startswith("math "):
            m_expr = re.sub(r"^(calculate|math)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "CALCULATE_MATH", "args": {"expression": m_expr}, "raw": raw}

        # 0. Voice Speech Speed Controller
        if "voice speed" in t or "speech rate" in t:
            sp_mode = t.replace("voice speed", "").replace("speech rate", "").strip()
            return {"intent": "SET_VOICE_SPEED", "args": {"mode": sp_mode}, "raw": raw}

        # 0. Account Security Auditor & Defense Guide
        if any(t.startswith(p) for p in ["audit password ", "test password ", "check password "]):
            pwd_txt = re.sub(r"^(audit password|test password|check password)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "AUDIT_PASSWORD", "args": {"password": pwd_txt}, "raw": raw}
        if any(kw in t for kw in ["account security", "secure account", "account defense", "how to secure"]):
            return {"intent": "ACCOUNT_DEFENSE", "args": {}, "raw": raw}

        # 0. Instagram Profile & ID Intelligence
        if any(t.startswith(prefix) for prefix in ["insta id ", "instagram profile ", "check insta ", "insta profile "]):
            user_txt = re.sub(r"^(insta id|instagram profile|check insta|insta profile)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "INSTAGRAM_LOOKUP", "args": {"username": user_txt}, "raw": raw}

        # 0. PDF Summary & Extraction Engine
        if t.startswith("summarize pdf "):
            pdf_p = re.sub(r"^summarize pdf\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "SUMMARIZE_PDF", "args": {"path": pdf_p}, "raw": raw}

        # 0. Clipboard Vault & History
        if any(kw in t for kw in ["clipboard history", "read clipboard", "show clipboard"]):
            return {"intent": "CLIPBOARD_HISTORY", "args": {}, "raw": raw}

        # 0. Smart Quick Reminder & Alarm
        if t.startswith("remind me in ") or t.startswith("set reminder "):
            return {"intent": "SET_REMINDER", "args": {"raw_cmd": raw}, "raw": raw}

        # 0. IP Address & Geolocation Telemetry
        if any(kw in t for kw in ["my ip", "ip address", "ip telemetry", "ip lookup"]):
            return {"intent": "MY_IP", "args": {}, "raw": raw}

        # 0. Multi-Language Translator
        if t.startswith("translate ") or "translate to " in t:
            return {"intent": "TRANSLATE_TEXT", "args": {"raw_cmd": raw}, "raw": raw}

        # 0. AI Image & Blueprint Generator
        if t.startswith("generate image ") or t.startswith("create blueprint "):
            prompt_txt = re.sub(r"^(generate image|create blueprint)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "GENERATE_IMAGE", "args": {"prompt": prompt_txt}, "raw": raw}

        # 0. Arc Reactor Power & Battery Health Monitor
        if any(kw in t for kw in ["battery status", "power status", "battery health", "power telemetry"]):
            return {"intent": "BATTERY_STATUS", "args": {}, "raw": raw}

        # 0. Pomodoro Sprint & Focus Timer
        if any(kw in t for kw in ["start focus", "pomodoro timer", "focus sprint", "start pomodoro"]):
            return {"intent": "START_FOCUS", "args": {}, "raw": raw}

        # 0. Wi-Fi Scanner & Network Ping Diagnostic
        if any(kw in t for kw in ["scan wifi", "wifi networks", "check wifi"]):
            return {"intent": "SCAN_WIFI", "args": {}, "raw": raw}

        # 0. Stark Terminal Mini Games
        if any(kw in t for kw in ["stark trivia", "play trivia", "play game", "mcu trivia"]):
            return {"intent": "PLAY_TRIVIA", "args": {}, "raw": raw}

        # 0. AI Workspace Memory & Context Recall
        if any(kw in t for kw in ["save workspace", "snapshot session", "save session"]):
            return {"intent": "SAVE_WORKSPACE", "args": {"task": raw}, "raw": raw}
        if any(kw in t for kw in ["what was i working on", "last session", "recall workspace"]):
            return {"intent": "RECALL_WORKSPACE", "args": {}, "raw": raw}

        # 0. System Telemetry & Statistics
        if any(kw in t for kw in ["system stats", "system status", "cpu usage", "ram usage", "disk usage", "battery status"]):
            return {"intent": "SYSTEM_STATS", "args": {}, "raw": raw}

        # 0. System Booster & RAM Optimizer
        if any(kw in t for kw in ["optimize system", "clean ram", "boost system", "free memory", "purge ram"]):
            return {"intent": "OPTIMIZE_SYSTEM", "args": {}, "raw": raw}

        # 0. Crypto & Financial Tracker
        if any(kw in t for kw in ["crypto prices", "bitcoin price", "crypto ticker", "check crypto", "crypto prices"]):
            return {"intent": "GET_CRYPTO", "args": {}, "raw": raw}

        # 0. Habit & Productivity Performance Tracker
        if "water" in t and any(k in t for k in ["log", "add", "drank"]):
            return {"intent": "LOG_WATER", "args": {}, "raw": raw}
        if "coding" in t and any(k in t for k in ["log", "hour", "hours", "time"]):
            return {"intent": "LOG_CODING", "args": {}, "raw": raw}
        if any(kw in t for kw in ["my habits", "habit summary", "daily streak"]):
            return {"intent": "HABIT_SUMMARY", "args": {}, "raw": raw}

        # 0. Encrypted File Vault
        if t.startswith("encrypt file "):
            fpath = re.sub(r"^encrypt file\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "ENCRYPT_FILE", "args": {"path": fpath}, "raw": raw}
        if t.startswith("decrypt file "):
            fpath = re.sub(r"^decrypt file\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "DECRYPT_FILE", "args": {"path": fpath}, "raw": raw}

        # 0. Microphone Voice Listening Mode
        if any(kw in t for kw in ["turn off mic", "disable mic", "stop listening", "text mode"]):
            return {"intent": "TOGGLE_TEXT_MODE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["voice mode", "turn on mic", "enable mic", "start listening", "mic mode"]):
            return {"intent": "TOGGLE_VOICE_MODE", "args": {}, "raw": raw}

        # 0. Stark Mark LXXXV Desktop HUD Interface (Exact Match Design)
        if any(kw in t for kw in ["mark 85 hud", "stark hud", "open mark 85", "hud design", "mark 85"]):
            return {"intent": "LAUNCH_MARK85_HUD", "args": {}, "raw": raw}

        # 0. 3D ULTRON Particle Orb Matrix Web App
        if any(kw in t for kw in ["ultron orb", "ultron ui", "particle orb", "ultron matrix"]):
            return {"intent": "ULTRON_ORB", "args": {}, "raw": raw}

        # 0. Realistic Live World News Telecast & Articles Window
        if any(kw in t for kw in ["what's happening over the world", "what is happening over the world", "what's happening in the world", "telecast news", "world news", "show live news", "world telecast", "live telecast", "world intelligence"]):
            return {"intent": "WORLD_TELECAST", "args": {}, "raw": raw}

        # 0. Custom Work & System Modes
        if "mode" in t and any(k in t for k in ["activate", "switch", "enable", "dev", "developer", "entertainment", "movie", "chill", "focus", "study", "security", "lockdown"]):
            m_name = re.sub(r".*(activate|switch to|enable|engage)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "ACTIVATE_MODE", "args": {"mode": m_name}, "raw": raw}

        # 0. Master Auto-Player (Catches ALL play / watch / stream / listen to directives)
        if any(t.startswith(prefix) for prefix in ["play ", "watch ", "stream ", "listen to ", "put on "]) or "play " in t:
            if not any(k in t for k in ["play matrix", "play arc reactor", "play trivia"]):
                return {"intent": "PLAY_MUSIC", "args": {"query": raw}, "raw": raw}

        # 0. Real Worldwide Web Search (Handles 'open google and search for ...', 'search chole bhature', etc.)
        if "search" in t or "google" in t or "find out" in t or "look up" in t:
            if not any(k in t for k in ["play ", "open app", "system stats", "security"]):
                query = re.sub(
                    r".*(open google and search for|open google and search|search worldwide for|search for|search|google and search for|google|find out|look up)\s+",
                    "", raw, flags=re.IGNORECASE
                ).strip()
                return {"intent": "SEARCH_WORLDWIDE", "args": {"query": query}, "raw": raw}

        # 0. Web Article Summarizer
        if "summarize article" in t or "summarize page" in t or "read article" in t or "summarize http" in t:
            url = re.sub(r".*(summarize article|summarize page|read article|summarize)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "SUMMARIZE_ARTICLE", "args": {"url": url}, "raw": raw}

        # 0. Personal Memory & Fact Vault
        if t.startswith("remember that ") or t.startswith("remember "):
            fact = re.sub(r"^(remember that|remember)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "REMEMBER_FACT", "args": {"fact": fact}, "raw": raw}

        if any(kw in t for kw in ["what do you remember", "recall memories", "my memories", "memory vault"]):
            return {"intent": "RECALL_FACTS", "args": {}, "raw": raw}

        # 0. Arc Reactor Battery Telemetry Guard
        if "battery" in t or "arc reactor power" in t:
            return {"intent": "BATTERY_STATUS", "args": {}, "raw": raw}

        # 0. Code Debugger AI
        if t.startswith("debug file ") or t.startswith("debug code ") or t.startswith("audit code "):
            target = re.sub(r"^(debug file|debug code|audit code)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "DEBUG_CODE", "args": {"target": target}, "raw": raw}

        # 0. Sticky Notes Dashboard
        if "sticky note" in t or "sticky notes" in t:
            if "clear" in t or "delete" in t:
                return {"intent": "STICKY_NOTE_CLEAR", "args": {}, "raw": raw}
            if "show" in t or "read" in t or "list" in t or "my" in t:
                return {"intent": "STICKY_NOTE_READ", "args": {}, "raw": raw}
            content = re.sub(r".*(add sticky note|sticky note|create sticky note)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "STICKY_NOTE_ADD", "args": {"content": content}, "raw": raw}

        # 0. Open Popular Websites & Apps
        if any(w in t for w in ["youtube", "spotify", "chatgpt", "github", "netflix", "reddit", "amazon", "google.com"]):
            return {"intent": "OPEN_WEBSITE", "args": {"site": t}, "raw": raw}

        # 0. Voice Selection & Model Change
        if t.startswith("change voice ") or t.startswith("set voice "):
            voice = re.sub(r"^(change voice|set voice)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "CHANGE_VOICE", "args": {"voice": voice}, "raw": raw}

        # 2. Volume Controls
        if "volume" in t:
            if "mute" in t:
                return {"intent": "SET_VOLUME", "args": {"action": "mute"}, "raw": raw}
            if "unmute" in t:
                return {"intent": "SET_VOLUME", "args": {"action": "unmute"}, "raw": raw}
            if "up" in t or "increase" in t or "raise" in t:
                return {"intent": "SET_VOLUME", "args": {"action": "up"}, "raw": raw}
            if "down" in t or "decrease" in t or "lower" in t:
                return {"intent": "SET_VOLUME", "args": {"action": "down"}, "raw": raw}

        # 0. Biometric Optical Hand Scanner & Multi-Sensor Calibration
        if any(kw in t for kw in ["scan my hand", "scan hand", "register hand", "calibrate hand"]):
            return {"intent": "SCAN_HAND", "args": {}, "raw": raw}

        # 0. System-Wide macOS Hand Gesture Automation & Pro Gesture Studio Software
        if any(kw in t for kw in ["gesture studio", "gesture software", "open gesture app", "pro gesture studio"]):
            return {"intent": "OPEN_GESTURE_STUDIO", "args": {}, "raw": raw}

        if any(kw in t for kw in ["switch app", "switch apps", "move app", "mac gesture", "control mac with gesture"]):
            if "stop" in t or "off" in t or "disable" in t:
                return {"intent": "STOP_MAC_GESTURE_CONTROL", "args": {}, "raw": raw}
            return {"intent": "START_MAC_GESTURE_CONTROL", "args": {}, "raw": raw}

        # 0. Hand Gesture Scroller (Priority)
        if any(kw in t for kw in ["gesture", "scroll with hand", "hand scroll", "gesture scroll"]):
            if "stop" in t or "off" in t or "disable" in t:
                return {"intent": "STOP_GESTURE_SCROLL", "args": {}, "raw": raw}
            return {"intent": "START_GESTURE_SCROLL", "args": {}, "raw": raw}

        # 3. Application Launcher
        open_match = re.search(r"\b(open|launch|start|run)\s+([a-zA-Z0-9\s]+)", t)
        if open_match:
            app_name = open_match.group(2).strip()
            # Exclude false positives like "open weather" or "gesture scroll"
            if app_name not in ["weather", "news", "camera", "gesture scroll", "gesture", "hand scroll"]:
                return {"intent": "OPEN_APP", "args": {"app_name": app_name}, "raw": raw}

        # 4. Screenshot
        if "screenshot" in t or "take a photo of screen" in t:
            return {"intent": "TAKE_SCREENSHOT", "args": {}, "raw": raw}

        # 0. Biometric Face Lock & Enrollment
        if "enroll face" in t or "register face" in t or "set face lock" in t:
            return {"intent": "ENROLL_FACE", "args": {}, "raw": raw}
        if "lock system" in t or "lock jarvis" in t or "face lock" in t:
            return {"intent": "LOCK_SYSTEM", "args": {}, "raw": raw}
        if "unlock system" in t or "unlock jarvis" in t or "scan to unlock" in t:
            return {"intent": "UNLOCK_SYSTEM", "args": {}, "raw": raw}

        # 5. Camera & Vision
        if any(kw in t for kw in ["verify face", "scan face", "who am i", "recognize me", "biometric scan"]):
            return {"intent": "VERIFY_FACE", "args": {}, "raw": raw}

        if any(kw in t for kw in ["camera", "take a picture", "snapshot", "take photo", "detect face"]):
            return {"intent": "CAMERA_SNAP", "args": {}, "raw": raw}

        # 6. Weather
        if "weather" in t or "temperature" in t or "forecast" in t:
            city_match = re.search(r"in\s+([a-zA-Z\s]+)", t)
            city = city_match.group(1).strip() if city_match else "London"
            return {"intent": "GET_WEATHER", "args": {"city": city}, "raw": raw}

        # 7. News
        if "news" in t or "headline" in t or "latest updates" in t:
            return {"intent": "GET_NEWS", "args": {}, "raw": raw}

        # 8. Web Search & Wikipedia
        if t.startswith("who is ") or t.startswith("what is ") or t.startswith("wikipedia "):
            topic = re.sub(r"^(who is|what is|wikipedia)\s+", "", t).strip()
            if not any(w in topic for w in ["your name", "the time", "the date"]):
                return {"intent": "WIKIPEDIA_SEARCH", "args": {"query": topic}, "raw": raw}

        if any(t.startswith(prefix) for prefix in ["search ", "google ", "search for ", "find "]):
            query = re.sub(r"^(search for|search|google|find)\s+", "", t).strip()
            return {"intent": "WEB_SEARCH", "args": {"query": query}, "raw": raw}

        # 9. Time & Date
        if any(kw in t for kw in ["time is it", "current time", "what time", "what's the time"]):
            return {"intent": "GET_TIME", "args": {}, "raw": raw}

        if any(kw in t for kw in ["date today", "current date", "what date", "what day is it"]):
            return {"intent": "GET_DATE", "args": {}, "raw": raw}

        # 0. Voice Telephony & Call Automation
        if t.startswith("call ") or t.startswith("dial ") or "make call" in t:
            target = re.sub(r"^(call|dial|make call to|make a call to)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "MAKE_CALL", "args": {"target": target}, "raw": raw}

        # 0. WhatsApp Automation & Contact Management (Priority)
        if t.startswith("save contact ") or t.startswith("add contact "):
            match = re.search(r"(?:save|add)\s+contact\s+(.+?)\s+phone\s+(\+?\d+)", raw, re.IGNORECASE)
            if match:
                c_name = match.group(1).strip()
                c_phone = match.group(2).strip()
                return {"intent": "SAVE_CONTACT", "args": {"name": c_name, "phone": c_phone}, "raw": raw}

        if "whatsapp" in t:
            target_match = re.search(r"whatsapp\s+(?:to\s+)?(.+?)\s+(?:message|text|saying)", raw, re.IGNORECASE)
            if target_match:
                target = target_match.group(1).strip()
            else:
                target = re.sub(r".*whatsapp\s+(?:to\s+)?", "", raw, flags=re.IGNORECASE).strip()

            msg_match = re.search(r"(?:message|text|saying)\s+(.+)", raw, re.IGNORECASE)
            message = msg_match.group(1).strip() if msg_match else "Greetings from JARVIS!"

            return {"intent": "SEND_WHATSAPP", "args": {"target": target, "message": message}, "raw": raw}

        # 10. Math & Calculation
        if any(t.startswith(prefix) for prefix in ["calculate ", "compute ", "solve "]) or (any(op in t for op in ["+", "*", "/", "sqrt"]) and not any(w in t for w in ["contact", "phone", "whatsapp", "email"])):
            expr = re.sub(r"^(calculate|compute|solve|what is)\s+", "", t).strip()
            return {"intent": "CALCULATE", "args": {"expression": expr}, "raw": raw}

        # 11. Notes & Todo Manager
        if "note" in t or "write down" in t or "remember that" in t or "todo" in t:
            if "read" in t or "show" in t or "list" in t:
                return {"intent": "READ_NOTES", "args": {}, "raw": raw}
            note_content = re.sub(r"^(note|write down|remember that|add note)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "ADD_NOTE", "args": {"content": note_content}, "raw": raw}

        # 12. Timers & Reminders
        if "timer" in t or "remind me" in t or "alarm" in t:
            num_match = re.search(r"(\d+)\s*(second|sec|minute|min|hour)", t)
            duration = int(num_match.group(1)) if num_match else 10
            unit = num_match.group(2) if num_match else "second"
            multiplier = 60 if "min" in unit else (3600 if "hour" in unit else 1)
            seconds = duration * multiplier
            return {"intent": "SET_TIMER", "args": {"seconds": seconds, "label": raw}, "raw": raw}

        # 13. Security Protocols & Audit
        if any(kw in t for kw in ["security audit", "security check", "house party protocol", "protocol lockdown", "protocol red"]):
            if "house party" in t:
                return {"intent": "TRIGGER_PROTOCOL", "args": {"protocol": "house party"}, "raw": raw}
            if "lockdown" in t or "protocol red" in t:
                return {"intent": "TRIGGER_PROTOCOL", "args": {"protocol": "lockdown"}, "raw": raw}
            return {"intent": "SECURITY_AUDIT", "args": {}, "raw": raw}

        # 14. Network Intelligence & Geolocation
        if any(kw in t for kw in ["my ip", "public ip", "network intel", "network status", "geolocation"]):
            return {"intent": "NETWORK_INTEL", "args": {}, "raw": raw}

        # 15. Arc Reactor & Smart Home Simulator
        if any(kw in t for kw in ["arc reactor", "lighting", "workshop light", "thermostat"]):
            if "light" in t:
                return {"intent": "SET_LIGHTING", "args": {"theme": raw}, "raw": raw}
            return {"intent": "ARC_REACTOR_STATUS", "args": {}, "raw": raw}

        # 16. Developer Tools & Terminal Execution
        if t.startswith("run command ") or t.startswith("terminal "):
            cmd = re.sub(r"^(run command|terminal)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "RUN_TERMINAL_CMD", "args": {"command": cmd}, "raw": raw}

        if "create pycharm project" in t or "create project" in t:
            p_name = re.sub(r".*(create pycharm project|create project)\s+", "", raw, flags=re.IGNORECASE).strip()
            if not p_name: p_name = "stark_project"
            return {"intent": "CREATE_PROJECT", "args": {"project_name": p_name}, "raw": raw}

        if "git status" in t:
            return {"intent": "GIT_STATUS", "args": {}, "raw": raw}

        # 17. Autonomous Multi-Step Planner (e.g. contains " then " or multiple commands)
        if " and then " in t or " then " in t or (t.count(" and ") >= 2):
            return {"intent": "AUTONOMOUS_GOAL", "args": {"goal": raw}, "raw": raw}

        # 18. Entertainment, MCU Easter Eggs, Roasts & Personalities
        if "i am iron man" in t:
            return {"intent": "EASTER_EGG_IRONMAN", "args": {}, "raw": raw}
        if "roast me" in t or "roast" in t:
            return {"intent": "ROAST_USER", "args": {}, "raw": raw}
        if "joke" in t:
            return {"intent": "GET_JOKE", "args": {}, "raw": raw}
        if "quote" in t or "mcu quote" in t:
            return {"intent": "GET_MCU_QUOTE", "args": {}, "raw": raw}
        if "flip coin" in t or "coin flip" in t:
            return {"intent": "FLIP_COIN", "args": {}, "raw": raw}
        if "roll dice" in t or "dice" in t:
            return {"intent": "ROLL_DICE", "args": {}, "raw": raw}
        if "fortune" in t or "prediction" in t:
            return {"intent": "GET_FORTUNE", "args": {}, "raw": raw}
        if "decide " in t or " or " in t:
            if "decide" in t or "should i" in t:
                return {"intent": "DECIDE_CHOICE", "args": {"choices": raw}, "raw": raw}

        # 19. AI Persona Switcher
        if "switch persona" in t or "switch mode" in t or "activate persona" in t:
            persona_name = re.sub(r".*(switch persona|switch mode|activate persona)\s+", "", t).strip()
            return {"intent": "SWITCH_PERSONA", "args": {"persona": persona_name}, "raw": raw}

        # 20. Interactive Terminal Games & Holograms
        if "play matrix" in t or "matrix rain" in t:
            return {"intent": "PLAY_MATRIX", "args": {}, "raw": raw}
        if "play arc reactor" in t or "reactor game" in t:
            return {"intent": "PLAY_REACTOR_GAME", "args": {}, "raw": raw}
        if "play trivia" in t or "marvel trivia" in t:
            return {"intent": "PLAY_TRIVIA", "args": {}, "raw": raw}
        if "hologram" in t or "suit matrix" in t:
            return {"intent": "SHOW_HOLOGRAM", "args": {}, "raw": raw}

        # 21. Desktop File Manager & Search
        if "organize desktop" in t or "clean desktop" in t:
            return {"intent": "ORGANIZE_DESKTOP", "args": {}, "raw": raw}
        if t.startswith("search file ") or t.startswith("find file "):
            fname = re.sub(r"^(search file|find file)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "SEARCH_FILE", "args": {"filename": fname}, "raw": raw}

        # 22. Speedtest Telemetry
        if "speedtest" in t or "internet speed" in t or "wifi speed" in t:
            return {"intent": "RUN_SPEEDTEST", "args": {}, "raw": raw}

        # 23. AI Art Generator
        if t.startswith("generate art ") or t.startswith("draw ") or t.startswith("create image "):
            return {"intent": "GENERATE_AI_ART", "args": {"prompt": raw}, "raw": raw}

        # 24. World Clock
        if "time in " in t:
            city_name = re.sub(r".*time in\s+", "", t).strip()
            return {"intent": "WORLD_CLOCK", "args": {"city": city_name}, "raw": raw}

        # 25. Crypto & Financial Telemetry
        if any(kw in t for kw in ["crypto", "bitcoin", "ethereum", "solana", "stock "]):
            asset = re.sub(r".*(crypto|stock)\s+", "", t).strip()
            return {"intent": "FINANCE_TICKER", "args": {"asset": asset}, "raw": raw}

        # 26. Iron Man Armor Vault & Mark Series
        if any(kw in t for kw in ["armor vault", "deploy mark", "hulkbuster", "suit specs", "mark 42", "mark 50", "mark 85"]):
            return {"intent": "ARMOR_VAULT", "args": {"suit": raw}, "raw": raw}

        # 27. Email Writer & Correspondence
        if "write email" in t or "compose email" in t or "draft email" in t:
            return {"intent": "WRITE_EMAIL", "args": {"query": raw}, "raw": raw}

        # 28. Currency Converter
        if "convert " in t and (" usd" in t or " inr" in t or " eur" in t or " gbp" in t or " to " in t):
            return {"intent": "CONVERT_CURRENCY", "args": {"query": raw}, "raw": raw}

        # 29. Pomodoro Focus Timer
        if "focus" in t or "pomodoro" in t:
            num_match = re.search(r"(\d+)", t)
            mins = int(num_match.group(1)) if num_match else 25
            return {"intent": "POMODORO_FOCUS", "args": {"minutes": mins}, "raw": raw}

        # 30. Daily Motivation
        if "motivation" in t or "quote of the day" in t or "inspiration" in t:
            return {"intent": "GET_MOTIVATION", "args": {}, "raw": raw}

        # 31. Zip / Archive Utility
        if t.startswith("zip folder ") or t.startswith("compress folder "):
            fpath = re.sub(r"^(zip folder|compress folder)\s+", "", raw, flags=re.IGNORECASE).strip()
            return {"intent": "ZIP_FOLDER", "args": {"folder": fpath}, "raw": raw}

        # 33. System Power (Lock / Sleep / Exit)
        if any(kw in t for kw in ["exit", "quit", "goodbye", "shutdown jarvis", "power off"]):
            return {"intent": "EXIT", "args": {}, "raw": raw}

        # Default fallback to LLM Conversational Brain
        return {"intent": "GENERAL_LLM", "args": {}, "raw": raw}
