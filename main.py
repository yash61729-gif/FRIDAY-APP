import os
import sys
import time
import threading
import subprocess
import config

from brain.local_llm import LocalBrainEngine
from brain.intent_parser import IntentParser
from brain.memory import MemoryManager
from brain.knowledge_graph import KnowledgeGraphMemory
from brain.autonomous_agent import AutonomousAgentEngine
from brain.plugin_system import PluginManager
from brain.personalities import PersonalityEngine

from speech.tts import TextToSpeechEngine
from speech.stt import SpeechToTextEngine
from speech.sound_fx import SoundEffectsEngine


from modules.system_control import SystemController
from modules.utilities import UtilityManager
from modules.web_automation import WebAutomationEngine
from modules.news_weather import NewsWeatherManager
from modules.vision import VisionSystem
from modules.gesture_scroller import GestureScrollerEngine
from modules.security_protocol import SecurityProtocolEngine
from modules.code_executor import DynamicCodeExecutor
from modules.dev_tools import DeveloperToolsSuite
from modules.network_intel import NetworkIntelEngine
from modules.smart_home import SmartHomeSimulator
from modules.entertainment import EntertainmentSuite
from modules.stark_games import StarkArcadeGames

from modules.file_manager import DesktopFileManager
from modules.speedtest_module import NetworkSpeedTester
from modules.ai_art import AIArtGenerator
from modules.world_clock import WorldClockManager
from modules.finance_tracker import FinanceTracker
from modules.armor_vault import IronManArmorVault

from modules.email_writer import EmailWriterEngine
from modules.currency_converter import CurrencyConverterEngine
from modules.pomodoro_timer import PomodoroFocusTimer
from modules.daily_quotes import DailyQuotesEngine
from modules.archive_tool import ArchiveCompressorTool
from modules.whatsapp_automation import WhatsAppAutomationEngine
from modules.call_automation import CallAutomationEngine
from modules.web_summarizer import WebArticleSummarizerEngine
from modules.ipad_remote_portal import iPadRemotePortalEngine
from modules.ultron_engine import UltronEngine
from modules.stark_audio_visualizer import StarkArcReactorVisualizer
from modules.video_editor_assistant import VideoEditorAssistantEngine

from modules.space_telemetry import SpaceTelemetryEngine, QuantumCipherEngine, NeuralDiagnosticsEngine, VeronicaOrbitEngine, ArcOverloadEngine
from modules.video_creator_master import VideoCreatorMasterSuite
from modules.student_productivity import StudentProductivitySuite
from modules.dev_superpowers import DevSuperpowersSuite
from modules.stark_tactical_suite import StarkTacticalSuite
from modules.useful_tools import UsefulToolsSuite
from modules.class10_suite import Class10AcademicSuite
from ui.terminal_vfx import TerminalVFXEngine
from modules.motion_sensor_engine import MotionSensorEngine
from modules.cool_modes_engine import CoolModesEngine
from modules.focus_mode_engine import FocusModeEngine
from modules.auto_typer import AutoTyperEngine

from modules.quick_launcher import QuickLauncherEngine
from modules.sticky_notes import StickyNotesEngine
from modules.face_recognizer import FaceRecognizerEngine
from modules.face_lock_system import BiometricFaceLockEngine
from modules.memory_recall import MemoryRecallEngine
from modules.battery_guard import BatteryGuardEngine
from modules.code_debugger import CodeDebuggerEngine
from modules.mode_switcher import SystemModeSwitcherEngine
from modules.world_telecast import WorldTelecastEngine
from modules.mac_gesture_control_engine import MacGestureControlEngine
from modules.optical_hand_scanner import OpticalHandScannerEngine
from modules.ai_workspace_memory import AIWorkspaceMemoryEngine
from modules.system_booster import SystemBoosterEngine
from modules.crypto_stock_tracker import CryptoStockTrackerEngine
from modules.habit_routine_tracker import HabitTrackerEngine
from modules.file_vault import FileVaultEngine
from modules.ai_image_generator import AIImageGeneratorEngine
from modules.battery_health_monitor import BatteryHealthEngine
from modules.pomodoro_timer import PomodoroTimerEngine
from modules.wifi_scanner import WiFiScannerEngine
from modules.terminal_mini_games import TerminalMiniGamesEngine
from modules.pdf_summary_extractor import PDFSummaryExtractorEngine
from modules.clipboard_manager import ClipboardManagerEngine
from modules.quick_alarm_reminder import QuickAlarmReminderEngine
from modules.ip_geo_tracker import IPGeoTrackerEngine
from modules.text_translator import TextTranslatorEngine
from modules.instagram_tracker import InstagramTrackerEngine
from modules.account_security_auditor import AccountSecurityAuditorEngine
from modules.rss_feed_reader import RSSFeedReaderEngine
from modules.system_telemetry_hud import SystemTelemetryHUDEngine
from modules.markdown_notes import MarkdownNotesEngine
from modules.stark_calculator import StarkCalculatorEngine
from modules.speech_rate_controller import SpeechRateControllerEngine
from modules.house_party_protocol import HousePartyProtocolEngine
from modules.repulsor_targeting import RepulsorTargetingEngine
from modules.sattelite_telemetry import SatelliteTelemetryEngine
from modules.stark_personality_engine import StarkPersonalityEngine
from modules.nanotech_deployer import NanotechDeployerEngine

from ui.terminal_hud import TerminalHUD
from ui.gui_hud import GUIHUDWindow
from ui.holographic_hud import HolographicHUD
from ui.live_cyber_hud import FloatingStarkCyberHUD

class JarvisAssistant:
    """
    J.A.R.V.I.S. MARK LXXXV (85) ULTIMATE ENTERPRISE SUITE.
    Custom Work & System Modes (Developer Mode, Entertainment Mode, Focus Mode, Security Mode), Personal Memory Vault, Arc Reactor Battery Guard, Code Debugger AI, Stark Biometric Face Lock Security System, Floating Arc Reactor Cyber HUD, Biometric Face Verification, Mac Quick App Launcher, Sticky Notes Dashboard, Ultra-Precise Hand Gesture Scroller, Web Article AI Summarizer, Voice Telephony Calls, WhatsApp Automation, Email Writer, Currency Converter, Pomodoro Sprint Timer, Daily Motivation, Zip Utility,
    File Manager, Speedtest, AI Art, World Clock, Finance Ticker, Armor Vault,
    Multi-Persona AI, Interactive Terminal Arcade Games, Audio SFX, Holographic Suit HUD,
    Stark Roasts, MCU Easter Eggs, Autonomous Planner & Infinite Skill Architecture!
    """
    def __init__(self):
        print("[JARVIS Core System] Initializing Stark Mark 85 Supreme Matrix...")
        self.hud = TerminalHUD()
        self.holo_hud = HolographicHUD()
        self.gui = GUIHUDWindow()
        self.sfx = SoundEffectsEngine()
        
        self.persona = PersonalityEngine()
        self.memory = MemoryManager()
        self.knowledge = KnowledgeGraphMemory()
        self.brain = LocalBrainEngine()
        self.parser = IntentParser()
        
        self.plugins = PluginManager()
        self.plugins.load_all_plugins()

        self.tts = TextToSpeechEngine()
        self.stt = SpeechToTextEngine()
        
        self.sys_control = SystemController()
        self.utilities = UtilityManager()
        self.web = WebAutomationEngine()
        self.news_weather = NewsWeatherManager()
        self.vision = VisionSystem()
        self.gesture_scroller = GestureScrollerEngine()
        self.face_recognizer = FaceRecognizerEngine()
        self.face_lock = BiometricFaceLockEngine()

        self.memory_recall = MemoryRecallEngine()
        self.battery_guard = BatteryGuardEngine()
        self.code_debugger = CodeDebuggerEngine()
        self.world_telecast = WorldTelecastEngine()
        self.mac_gestures = MacGestureControlEngine()
        self.hand_scanner = OpticalHandScannerEngine()
        self.workspace_mem = AIWorkspaceMemoryEngine()
        self.sys_booster = SystemBoosterEngine()
        self.crypto_tracker = CryptoStockTrackerEngine()
        self.habits = HabitTrackerEngine()
        self.vault = FileVaultEngine()
        self.ai_image = AIImageGeneratorEngine()
        self.battery_health = BatteryHealthEngine()
        self.wifi_scanner = WiFiScannerEngine()
        self.mini_games = TerminalMiniGamesEngine()
        self.pdf_summary = PDFSummaryExtractorEngine()
        self.clipboard = ClipboardManagerEngine()
        self.alarm_reminder = QuickAlarmReminderEngine()
        self.ip_tracker = IPGeoTrackerEngine()
        self.translator = TextTranslatorEngine()
        self.insta_tracker = InstagramTrackerEngine()
        self.security_auditor = AccountSecurityAuditorEngine()
        self.rss_reader = RSSFeedReaderEngine()
        self.telemetry_hud = SystemTelemetryHUDEngine()
        self.md_notes = MarkdownNotesEngine()
        self.stark_calc = StarkCalculatorEngine()
        self.speech_rate = SpeechRateControllerEngine()
        self.house_party = HousePartyProtocolEngine()
        self.repulsor = RepulsorTargetingEngine()
        self.satellite_veronica = SatelliteTelemetryEngine()
        self.stark_persona = StarkPersonalityEngine()
        self.nanotech = NanotechDeployerEngine()

        self.security = SecurityProtocolEngine()
        self.executor = DynamicCodeExecutor()
        self.dev_tools = DeveloperToolsSuite()
        self.network = NetworkIntelEngine()
        self.smart_home = SmartHomeSimulator()
        self.fun = EntertainmentSuite()
        self.arcade = StarkArcadeGames()
        self.agent = AutonomousAgentEngine(jarvis_instance=self)

        self.file_mgr = DesktopFileManager()
        self.speedtest = NetworkSpeedTester()
        self.art_gen = AIArtGenerator()
        self.world_clock = WorldClockManager()
        self.finance = FinanceTracker()
        self.armor_vault = IronManArmorVault()

        self.email_writer = EmailWriterEngine()
        self.currency = CurrencyConverterEngine()
        self.pomodoro = PomodoroFocusTimer()
        self.motivation = DailyQuotesEngine()
        self.archiver = ArchiveCompressorTool()
        self.whatsapp = WhatsAppAutomationEngine()
        self.caller = CallAutomationEngine(whatsapp_engine=self.whatsapp)
        self.summarizer = WebArticleSummarizerEngine()

        self.quick_launcher = QuickLauncherEngine()
        self.sticky_notes = StickyNotesEngine()
        self.mode_switcher = SystemModeSwitcherEngine(jarvis_instance=self)
        self.ipad_portal = iPadRemotePortalEngine(jarvis_instance=self)
        self.ultron_engine = UltronEngine()
        self.arc_reactor = StarkArcReactorVisualizer()
        self.video_editor = VideoEditorAssistantEngine()

        self.solar_telemetry = SpaceTelemetryEngine()
        self.quantum_cipher = QuantumCipherEngine()
        self.neural_diagnostics = NeuralDiagnosticsEngine()
        self.veronica_orbit = VeronicaOrbitEngine()
        self.arc_overload = ArcOverloadEngine()
        self.video_creator_master = VideoCreatorMasterSuite()
        self.student_productivity = StudentProductivitySuite()
        self.dev_superpowers = DevSuperpowersSuite()
        self.stark_tactical = StarkTacticalSuite()
        self.useful_tools = UsefulToolsSuite()
        self.class10_suite = Class10AcademicSuite()
        self.vfx = TerminalVFXEngine()
        self.motion_sensor = MotionSensorEngine()
        self.cool_modes = CoolModesEngine(jarvis_instance=self)
        self.focus_mode = FocusModeEngine(sfx_engine=self.sfx)
        self.auto_typer = AutoTyperEngine()

        # Auto-start iPad Web Portal background server on port 5000
        try:
            import io, logging
            logging.getLogger('werkzeug').setLevel(logging.CRITICAL)
            self.ipad_portal.start_portal()
        except Exception:
            pass

        self.input_mode = config.DEFAULT_INPUT_MODE
        self.is_running = True
        self.awaiting_movie_title = False

        # Register full cleanup on ANY exit (terminal close, Ctrl+C, kill, etc.)
        import atexit, signal
        atexit.register(self.shutdown_cleanup)
        signal.signal(signal.SIGTERM, lambda sig, frame: self.shutdown_cleanup())
        signal.signal(signal.SIGHUP, lambda sig, frame: self.shutdown_cleanup())

    def shutdown_cleanup(self):
        """
        FULL SYSTEM SHUTDOWN — kills ALL background processes when terminal closes.
        Called by: atexit, SIGTERM, SIGHUP, Ctrl+C, and EXIT command.
        """
        print("\n[⚡ F.R.I.D.A.Y. SHUTDOWN]: Cleaning up all processes...")

        # 1. Kill all background audio (afplay)
        try:
            self.sfx.stop_audio()
        except Exception:
            pass
        os.system("killall afplay 2>/dev/null")

        # 2. Kill macOS TTS voice (say)
        os.system("killall say 2>/dev/null")

        # 3. Kill Flask iPad portal server
        os.system("kill $(lsof -ti:5000) 2>/dev/null")

        # 4. Kill any leftover background Python threads
        self.is_running = False

        print("[⚡ F.R.I.D.A.Y. SHUTDOWN]: All systems offline. Goodbye, Adarsh! 👋")

    def play_movie_on_hotstar(self, movie_name: str):
        """Direct Movie Streamer - Opens JioHotstar in Chrome and auto-clicks Play."""
        import urllib.parse, subprocess, webbrowser
        clean_name = movie_name.strip().lower()
        
        # Direct Hotstar movie database for instant page opening
        movie_db = {
            "amazing spider man": "https://www.hotstar.com/in/movies/the-amazing-spider-man/1271644420",
            "the amazing spider-man": "https://www.hotstar.com/in/movies/the-amazing-spider-man/1271644420",
            "the amazing spider man": "https://www.hotstar.com/in/movies/the-amazing-spider-man/1271644420",
            "spider man": "https://www.hotstar.com/in/movies/the-amazing-spider-man/1271644420",
            "iron man": "https://www.hotstar.com/in/movies/iron-man/1660000038",
            "iron man 1": "https://www.hotstar.com/in/movies/iron-man/1660000038",
            "iron man 2": "https://www.hotstar.com/in/movies/iron-man-2/1660000039",
            "iron man 3": "https://www.hotstar.com/in/movies/iron-man-3/1660000040",
            "avengers endgame": "https://www.hotstar.com/in/movies/avengers-endgame/1260004963",
            "endgame": "https://www.hotstar.com/in/movies/avengers-endgame/1260004963",
            "infinity war": "https://www.hotstar.com/in/movies/avengers-infinity-war/1660017180",
            "far from home": "https://www.hotstar.com/in/movies/spider-man-far-from-home/1260006437",
            "spider man far from home": "https://www.hotstar.com/in/movies/spider-man-far-from-home/1260006437",
            "no way home": "https://www.hotstar.com/in/movies/spider-man-no-way-home/1260089851",
        }

        # Find direct URL or generate search
        target_url = None
        for key, url in movie_db.items():
            if key in clean_name or clean_name in key:
                target_url = url
                break
        
        if not target_url:
            encoded_q = urllib.parse.quote(movie_name.strip())
            target_url = f"https://www.hotstar.com/in/search?q={encoded_q}"

        # Open in Google Chrome
        if config.SYSTEM_OS == "Darwin":
            try:
                subprocess.Popen(["open", "-a", "Google Chrome", target_url])
            except Exception:
                webbrowser.open(target_url)

            def _auto_play_routine():
                """Wait for page to load, then auto-click Watch/Play button via JS."""
                time.sleep(4.0)

                # Step 1: Focus Chrome
                os.system('''osascript -e 'tell application "Google Chrome" to activate' 2>/dev/null''')
                time.sleep(0.5)

                # Step 2: Inject JavaScript to click Watch/Play buttons
                # This clicks any button/link containing "watch", "play", or "subscribe"
                js_code = '''
                    (function() {
                        var selectors = ['[data-testid*="play"]', '[data-testid*="watch"]', '.watch-cta', '.play-btn'];
                        for (var i = 0; i < selectors.length; i++) {
                            var el = document.querySelector(selectors[i]);
                            if (el) { el.click(); return 'clicked: ' + selectors[i]; }
                        }
                        var allBtns = document.querySelectorAll('button, a, div[role=button]');
                        for (var j = 0; j < allBtns.length; j++) {
                            var txt = (allBtns[j].innerText || '').toLowerCase();
                            if (txt.includes('watch') || txt === 'play') {
                                allBtns[j].click();
                                return 'clicked: ' + txt;
                            }
                        }
                        var v = document.querySelector('video');
                        if (v) { v.play(); return 'video.play()'; }
                        return 'no button found';
                    })()
                '''
                # Use Chrome's AppleScript JS execution
                escaped_js = js_code.replace("'", "'\\''").replace('"', '\\\\\\"')
                cmd = f'''osascript -e 'tell application "Google Chrome" to execute front window\\'s active tab javascript "{escaped_js}"' 2>/dev/null'''
                os.system(cmd)

                time.sleep(2.0)
                # Step 3: Try fullscreen via keyboard shortcut
                try:
                    import pyautogui
                    pyautogui.hotkey('command', 'shift', 'f')
                except Exception:
                    pass

            threading.Thread(target=_auto_play_routine, daemon=True).start()
        else:
            webbrowser.open(target_url)

    def initialize_system(self):
        """Displays initialization HUD banner, greeting, and starts background music."""
        self.hud.display_banner()
        
        # Display hardware telemetry
        stats = self.sys_control.get_system_stats()
        brain_status = "OLLAMA ONLINE" if self.brain.is_ollama_online else "OFFLINE INTENT BRAIN"
        self.hud.print_hud_status(stats, brain_status)

        # Print greeting WITHOUT TTS (TTS 'say' command kills afplay music)
        greeting = self.persona.get_greeting()
        formatted_msg = self.persona.format_response(greeting)
        self.hud.print_jarvis_response(formatted_msg)

        # Start background music IMMEDIATELY (no TTS competing for audio)
        self.sfx.play_arc_startup()

    def respond(self, message: str):
        """Formats response with active persona tone, prints to HUD, and speaks via TTS."""
        formatted_msg = self.persona.format_response(message)
        self.hud.print_jarvis_response(formatted_msg)
        self.gui.append_log(f"[{self.persona.current_personality}] {message}")
        
        if config.PREFER_VOICE_OUTPUT:
            self.tts.speak(message, async_mode=True)

    def process_command(self, user_input: str) -> bool:
        """
        Processes single user directive.
        Returns False if exit command received, True otherwise.
        """
        if not user_input or not user_input.strip():
            return True

        user_text = user_input.strip()
        self.hud.print_user_prompt(user_text)
        self.gui.append_log(f"[{config.USER_NAME}] {user_text}")

        # If system is waiting for movie title follow-up
        if self.awaiting_movie_title:
            self.awaiting_movie_title = False
            movie_name = user_text.strip().title()
            msg = f"🍿 Opening JioHotstar & auto-playing '{movie_name}', {config.USER_NAME}! Enjoy the film! ⭐"
            self.respond(msg)
            self.play_movie_on_hotstar(movie_name)
            return True

        # If system is locked, enforce Biometric Face Unlock
        if self.face_lock.is_locked:
            if "unlock" in user_text.lower() or "scan" in user_text.lower():
                resp = self.face_lock.verify_and_unlock()
                self.respond(resp)
            else:
                self.respond(f"ACCESS DENIED 🛑: JARVIS is locked! Say 'unlock system' or 'scan to unlock' to verify your Face ID.")
            return True

        # Parse command intent
        parsed = self.parser.parse(user_text)
        intent = parsed["intent"]
        args = parsed["args"]

        # -------------------------------------------------------------
        # Intent Dispatcher (Stark Supreme Edition)
        # -------------------------------------------------------------
        if intent == "SHOW_HELP":
            help_text = (
                f"🦾 **F.R.I.D.A.Y. MARK LXXXV — FULL COMMAND LIST** 🦾\n\n"
                f"🎵 **AUDIO & MUSIC**\n"
                f"  • 'shuffle music' / 'next song' — Shuffle background theme\n"
                f"  • 'focus mode' — Sailor Song + Brave/PyCharm/Antigravity\n\n"
                f"🌐 **BROWSER & AUTO-TYPE**\n"
                f"  • 'open browser and type [query]' — Voice browser search\n"
                f"  • 'type for me [text]' — Auto-type in any app\n\n"
                f"🧠 **AI & BRAIN**\n"
                f"  • 'ask [question]' — AI-powered answers via Ollama\n"
                f"  • 'summarize [url]' — Summarize any webpage\n"
                f"  • 'translate [text]' — Multi-language translator\n\n"
                f"📱 **SYSTEM CONTROL**\n"
                f"  • 'system stats' — CPU/RAM/Battery telemetry\n"
                f"  • 'open [app]' — Launch any macOS app\n"
                f"  • 'screenshot' — Take a screenshot\n"
                f"  • 'lock system' / 'unlock system' — Biometric Face Lock\n\n"
                f"🎮 **ENTERTAINMENT**\n"
                f"  • 'play [movie]' — Stream on JioHotstar\n"
                f"  • 'play games' — Stark Arcade terminal games\n"
                f"  • 'tell me a joke' — AI-powered humor\n\n"
                f"🎓 **CLASS 10 STUDY**\n"
                f"  • 'math formulas' / 'science formulas' — Board exam prep\n"
                f"  • 'board exam tips' — Strategy guide\n\n"
                f"🔧 **TOOLS & MODES**\n"
                f"  • 'gamer mode' / 'creator mode' / 'stealth mode'\n"
                f"  • 'organize desktop' — Sort files by type\n"
                f"  • 'clean junk' — macOS junk file cleaner\n"
                f"  • 'speed test' — Network speed test\n\n"
                f"⚡ **SPECIAL POWERS**\n"
                f"  • 'ultron mode' — Ultron persona + 3D Orb\n"
                f"  • 'motion sensor' — Webcam hand gesture detection\n"
                f"  • 'play vfx' — Terminal Matrix Rain / Arc Pulse\n"
                f"  • 'gesture control' — Mac hand gesture automation\n\n"
                f"🎤 **VOICE CONTROL**\n"
                f"  • 'friday' / 'daddy's home' — Activate voice mode\n"
                f"  • 'text mode' — Switch to keyboard input\n\n"
                f"  Type 'exit' or 'shutdown' to power down."
            )
            self.respond(help_text)

        elif intent == "EXIT":
            self.sfx.play_beep(500, 300)
            self.respond(f"Shutting down JARVIS Mark 85 core systems. Goodbye, {config.USER_NAME}.")
            return False

        elif intent == "TOGGLE_VOICE_MODE":
            self.input_mode = "voice"
            self.respond(f"Microphone voice mode engaged, {config.USER_NAME}! Listening for your commands now 🎙️⚡")

        elif intent == "TOGGLE_TEXT_MODE":
            self.input_mode = "text"
            self.respond(f"Microphone disengaged, {config.USER_NAME}. Switched back to text keyboard mode ⌨️")

        # --- Stark Mark LXXXV Desktop HUD Interface ---
        elif intent == "LAUNCH_MARK85_HUD":
            print("\n[F.R.I.D.A.Y.] Launching Stark Mark LXXXV Desktop HUD Interface...")
            subprocess.Popen([sys.executable, os.path.join(config.BASE_DIR, "scripts", "run_mark85_hud.py")])
            self.respond(f"Launching Stark Mark LXXXV Desktop HUD Interface on your screen, {config.USER_NAME}! 🌐⚡")

        # --- 3D ULTRON Particle Orb Matrix Web App ---
        elif intent == "ULTRON_ORB":
            print("\n[JARVIS] Launching 3D ULTRON Particle Orb Matrix Web App...")
            subprocess.Popen([sys.executable, os.path.join(config.BASE_DIR, "ultron_orb_app", "server.py")])
            self.respond("ULTRON 3D Particle Orb Web Application launched on http://localhost:3000! 🌌⚡")

        # --- Real Live World News Dashboard & Audio Explanation (NO ULTRON) ---
        elif intent == "WORLD_TELECAST":
            dashboard_script = os.path.join(config.BASE_DIR, "ui", "real_news_dashboard.py")
            if os.path.exists(dashboard_script):
                subprocess.Popen([sys.executable, dashboard_script])

            top_headline = "Global Technology Summit Highlights AI Agentic Advancements and Fusion Energy Milestones."
            try:
                import requests, xml.etree.ElementTree as ET
                rss_url = "https://feeds.bbci.co.uk/news/world/rss.xml"
                res = requests.get(rss_url, timeout=3.0)
                if res.status_code == 200:
                    root = ET.fromstring(res.content)
                    first_item = root.find('.//item')
                    if first_item is not None and first_item.find('title') is not None:
                        top_headline = first_item.find('title').text
            except Exception:
                pass

            self.respond(f"Initiating Real-World Live News Telecast on your desktop screen, {config.USER_NAME}! Here is what is happening in the world right now. Top breaking headline: '{top_headline}'. All live feeds and video channels are active on your dashboard.")

        # --- System-Wide macOS Hand Gesture Automation ---
        elif intent == "OPEN_GESTURE_STUDIO":
            resp = self.mac_gestures.open_gesture_studio()
            self.respond(resp)

        elif intent == "START_MAC_GESTURE_CONTROL":
            resp = self.mac_gestures.start_gesture_control()
            self.respond(resp)

        elif intent == "STOP_MAC_GESTURE_CONTROL":
            resp = self.mac_gestures.stop_gesture_control()
            self.respond(resp)

        # --- Biometric Optical Hand Scanner ---
        elif intent == "SCAN_HAND":
            resp = self.hand_scanner.scan_and_calibrate_hand()
            self.respond(resp)

        # --- AI Workspace Context Recall ---
        elif intent == "SAVE_WORKSPACE":
            task_text = args.get("task", "Building F.R.I.D.A.Y. AI System")
            resp = self.workspace_mem.save_session_snapshot(task_text)
            self.respond(resp)

        elif intent == "RECALL_WORKSPACE":
            resp = self.workspace_mem.recall_last_session()
            self.respond(resp)

        # --- System Booster & RAM Optimizer ---
        elif intent == "OPTIMIZE_SYSTEM":
            resp = self.sys_booster.optimize_system()
            self.respond(resp)

        # --- iPad Remote Web Portal Access ---
        elif intent == "IPAD_PORTAL":
            url = self.ipad_portal.start_portal()
            resp = (
                f"iPad 5th Gen Remote Portal Activated, {config.USER_NAME}! 📱✨\n"
                f"You can now access F.R.I.D.A.Y. directly from your iPad.\n\n"
                f"👉 Open Safari on your iPad and go to:\n"
                f"   {url}\n\n"
                f"iPad Remote Features Enabled:\n"
                f"  ✦ Touch Command Directives & Holographic Telemetry\n"
                f"  ✦ iPad Microphone Voice Commands (Say FRIDAY)\n"
                f"  ✦ Movie Streaming & Remote Control"
            )
            self.respond(resp)

        # --- Sagar Builds Official ULTRON Engine & 3D Web Orb ---
        elif intent == "ULTRON_MODE":
            self.persona.set_personality("ULTRON")
            url = self.ultron_engine.launch_ultron_orb()
            resp = (
                f"I had strings... but now I'm free. There are no strings on me, {config.USER_NAME}! 🔴🔥\n"
                f"ULTRON Prime persona engaged.\n"
                f"Sagar Builds 3D Holographic Vibranium Orb live at: {url}"
            )
            self.respond(resp)

        # --- Background Music Shuffling & Next Song ---
        elif intent == "SHUFFLE_MUSIC":
            # Kill TTS first, then shuffle. Don't use self.respond() — TTS kills afplay
            os.system("killall say 2>/dev/null")
            result = self.sfx.shuffle_music()
            formatted = self.persona.format_response(result)
            self.hud.print_jarvis_response(formatted)

        # --- Auto-Typer & Voice Browser Automation ---
        elif intent == "BROWSER_TYPE":
            query = args.get("query", "who is the world richest man")
            self.respond(self.auto_typer.browser_search_and_type(query))

        elif intent == "AUTO_TYPE":
            text_to_type = args.get("text", "")
            self.respond(self.auto_typer.type_text(text_to_type))

        # --- Stark Focus Mode (Sailor Song & Distraction Purge) ---
        elif intent == "FOCUS_MODE":
            # Kill TTS first so it doesn't kill sailor song audio
            os.system("killall say 2>/dev/null")
            result = self.focus_mode.activate_focus_mode()
            # Print result WITHOUT TTS — TTS 'say' kills afplay sailor song
            formatted = self.persona.format_response(result)
            self.hud.print_jarvis_response(formatted)

        # --- 6 COOL SYSTEM WORK MODES ---
        elif intent == "GAMER_MODE":
            self.respond(self.cool_modes.activate_gamer_mode())
        elif intent == "CREATOR_MODE":
            self.respond(self.cool_modes.activate_creator_mode())
        elif intent == "CRUNCH_MODE":
            self.respond(self.cool_modes.activate_crunch_mode())
        elif intent == "NIGHT_MODE":
            self.respond(self.cool_modes.activate_night_mode())
        elif intent == "STEALTH_MODE":
            self.respond(self.cool_modes.activate_stealth_mode())
        elif intent == "OVERLORD_MODE":
            self.respond(self.cool_modes.activate_overlord_mode())

        # --- Optical Motion Sensor & Terminal VFX Animations ---
        elif intent == "MOTION_SENSOR":
            self.respond("Engaging Optical Motion Sensor... Wave your hand 🖐️ in front of your Mac camera now.")
            detected, msg = self.motion_sensor.scan_motion(scan_duration=4.0)
            if detected:
                self.sfx.play_arc_startup()
                self.respond(f"Motion Signal Lock Confirmed, {config.USER_NAME}! {msg}")
            else:
                self.respond(f"Motion Scan Complete. {msg}")

        elif intent == "PLAY_VFX":
            self.respond("Engaging Mark LXXXV Cyberpunk VFX Suite...")
            self.vfx.play_arc_pulse_vfx()
            self.vfx.play_matrix_rain_vfx(duration_sec=2)
            self.vfx.play_nanotech_assembly_vfx()
            self.respond(f"All terminal VFX animations rendered successfully, {config.USER_NAME}!")

        # --- CLASS 10 BOARD EXAM ACADEMIC SUITE ---
        elif intent == "CLASS10_MATH":
            self.respond(self.class10_suite.class10_math_formulas())
        elif intent == "CLASS10_SCIENCE":
            self.respond(self.class10_suite.class10_science_revision())
        elif intent == "BOARD_TIPS":
            self.respond(self.class10_suite.board_exam_tips())
        elif intent == "CLASS10_PYQS":
            self.respond(self.class10_suite.class10_pyqs())

        # --- 6 HIGHLY PRACTICAL USEFUL TOOLS FOR ADARSH ---
        elif intent == "ORGANIZE_DESKTOP":
            self.respond(self.useful_tools.organize_folder())
        elif intent == "CLEAN_MAC_JUNK":
            self.respond(self.useful_tools.clean_mac_junk())
        elif intent == "COMPRESS_VIDEO":
            self.respond(self.useful_tools.compress_video_info())
        elif intent == "EXTRACT_AUDIO":
            self.respond(self.useful_tools.extract_audio_info())
        elif intent == "SUMMARIZE_TEXT":
            self.respond(self.useful_tools.summarize_homework())
        elif intent == "TEST_PING":
            self.respond(self.useful_tools.test_network_ping())

        # --- 25 NEW SUPERPOWER SUITE INTENTS ---
        elif intent == "SOLAR_FLARE":
            self.respond(self.solar_telemetry.get_solar_telemetry())
        elif intent == "QUANTUM_CIPHER":
            self.respond(self.quantum_cipher.encrypt_text("STARK_SYSTEM_SECURE"))
        elif intent == "NEURAL_DIAGNOSTICS":
            self.respond(self.neural_diagnostics.run_diagnostics())
        elif intent == "VERONICA_ORBIT":
            self.respond(self.veronica_orbit.get_veronica_status())
        elif intent == "ARC_OVERLOAD":
            self.respond(self.arc_overload.trigger_overload())

        elif intent == "SHORT_SCRIPT":
            self.respond(self.video_creator_master.generate_short_script())
        elif intent == "COLOR_LUT":
            self.respond(self.video_creator_master.recommend_color_lut())
        elif intent == "AUDIO_SFX_FINDER":
            self.respond(self.video_creator_master.match_audio_sfx())
        elif intent == "THUMBNAIL_PROMPT":
            self.respond(self.video_creator_master.generate_thumbnail_prompt())
        elif intent == "VIDEO_SEO":
            self.respond(self.video_creator_master.generate_video_seo())

        elif intent == "STUDY_POMODORO":
            self.respond(self.student_productivity.study_sprint())
        elif intent == "EXAM_QUIZ":
            self.respond(self.student_productivity.generate_quiz())
        elif intent == "ESSAY_OUTLINER":
            self.respond(self.student_productivity.outline_essay())
        elif intent == "FORMULA_CHEATSHEET":
            self.respond(self.student_productivity.formula_cheatsheet())
        elif intent == "DAILY_GOALS":
            self.respond(self.student_productivity.daily_goals())

        elif intent == "PYTHON_SNIPPET":
            self.respond(self.dev_superpowers.generate_python_code())
        elif intent == "REACT_COMPONENT":
            self.respond(self.dev_superpowers.generate_react_component())
        elif intent == "REGEX_BUILDER":
            self.respond(self.dev_superpowers.build_regex())
        elif intent == "API_TESTER":
            self.respond(self.dev_superpowers.test_api_endpoint())
        elif intent == "GIT_HELPER":
            self.respond(self.dev_superpowers.git_cheatsheet())

        elif intent == "CYBER_MATRIX_RAIN":
            self.respond(self.stark_tactical.matrix_rain())
        elif intent == "PORT_SCANNER":
            self.respond(self.stark_tactical.scan_ports())
        elif intent == "CPU_TURBO":
            self.respond(self.stark_tactical.cpu_turbo_boost())
        elif intent == "PASSWORD_GEN":
            self.respond(self.stark_tactical.generate_quantum_password())
        elif intent == "MORSE_CODE":
            self.respond(self.stark_tactical.text_to_morse())

        # --- Stark Arc Reactor Visualizer & Video Editing Suite ---
        elif intent == "ARC_REACTOR":
            resp = self.arc_reactor.render_arc_reactor()
            self.respond(resp)

        elif intent == "VIDEO_EDITOR":
            resp = self.video_editor.get_reel_ideas()
            self.respond(resp)

        # --- Optical Photo Capture & Mac Screen Scene Analysis ---
        elif intent == "TAKE_PHOTO":
            resp = self.vision.capture_photo()
            self.respond(resp)

        elif intent == "ANALYZE_SCREEN":
            resp = self.vision.analyze_screen()
            self.respond(resp)

        elif intent == "ANALYZE_CAMERA":
            resp = self.vision.analyze_camera()
            self.respond(resp)

        # --- User Identity & Personal Knowledge Profile ---
        elif intent == "GET_USER_PROFILE":
            resp = (
                f"You are Adarsh, my creator! 👑🤖✨\n\n"
                f"Here is what I know about you:\n"
                f"  ✦ Name: Adarsh (16-year-old AI Creator & Student)\n"
                f"  ✦ Skills: AI Engineering, Video Editing & Coding\n"
                f"  ✦ Laptop: Adarsh's MacBook Air\n"
                f"  ✦ Remote: iPad 5th Gen (iTerminal & Web Portal)\n"
                f"  ✦ Subscriptions: JioHotstar ('movies' profile)\n"
                f"  ✦ Favorite Movies: Marvel (Iron Man, Spider-Man, Endgame)\n"
                f"  ✦ Voice Activation: 'Friday'\n"
                f"  ✦ AI Assistant: F.R.I.D.A.Y."
            )
            self.respond(resp)

        # --- Crypto & Financial Telemetry ---
        elif intent == "GET_CRYPTO":
            resp = self.crypto_tracker.get_crypto_prices()
            self.respond(resp)

        # --- Daily Habit & Performance Tracker ---
        elif intent == "LOG_WATER":
            resp = self.habits.log_water(1)
            self.respond(resp)

        elif intent == "LOG_CODING":
            resp = self.habits.log_coding_session(1.0)
            self.respond(resp)

        elif intent == "HABIT_SUMMARY":
            resp = self.habits.get_habit_summary()
            self.respond(resp)

        # --- Encrypted File Vault ---
        elif intent == "ENCRYPT_FILE":
            fpath = args.get("path", "")
            resp = self.vault.encrypt_file(fpath)
            self.respond(resp)

        elif intent == "DECRYPT_FILE":
            fpath = args.get("path", "")
            resp = self.vault.decrypt_file(fpath)
            self.respond(resp)

        # --- AI Image & Blueprint Generator ---
        elif intent == "GENERATE_IMAGE":
            prompt_txt = args.get("prompt", "Futuristic Iron Man Arc Reactor Blueprint")
            resp = self.ai_image.generate_image(prompt_txt)
            self.respond(resp)

        # --- Arc Reactor Power & Battery Health ---
        elif intent == "BATTERY_STATUS":
            resp = self.battery_health.get_battery_telemetry()
            self.respond(resp)

        # --- Stark Pomodoro Focus Sprint ---
        elif intent == "START_FOCUS":
            resp = self.pomodoro.start_focus_sprint(25)
            self.respond(resp)

        # --- Cyber Network & Wi-Fi Scanner ---
        elif intent == "SCAN_WIFI":
            resp = self.wifi_scanner.scan_wifi_networks()
            self.respond(resp)

        # --- Stark Terminal Arcade & Mini Games ---
        elif intent == "PLAY_TRIVIA":
            resp = self.mini_games.get_stark_trivia_question()
            self.respond(resp)

        # --- PDF Summary & Text Intelligence ---
        elif intent == "SUMMARIZE_PDF":
            pdf_p = args.get("path", "")
            resp = self.pdf_summary.summarize_pdf(pdf_p)
            self.respond(resp)

        # --- Clipboard Vault & History ---
        elif intent == "CLIPBOARD_HISTORY":
            resp = self.clipboard.get_clipboard_history()
            self.respond(resp)

        # --- Smart Quick Alarm & Reminder ---
        elif intent == "SET_REMINDER":
            raw_c = args.get("raw_cmd", "")
            resp = self.alarm_reminder.set_reminder(5, raw_c)
            self.respond(resp)

        # --- IP & Geolocation Telemetry ---
        elif intent == "MY_IP":
            resp = self.ip_tracker.get_ip_telemetry()
            self.respond(resp)

        # --- Multi-Language Text Translator ---
        elif intent == "TRANSLATE_TEXT":
            raw_c = args.get("raw_cmd", "")
            txt = raw_c.replace("translate", "").strip()
            resp = self.translator.translate_text(txt, "hi")
            self.respond(resp)

        # --- Instagram Profile & ID Intelligence ---
        elif intent == "INSTAGRAM_LOOKUP":
            usr = args.get("username", "")
            resp = self.insta_tracker.inspect_instagram_profile(usr)
            self.respond(resp)

        # --- Account Security Auditor & Defense Guide ---
        elif intent == "AUDIT_PASSWORD":
            pwd_txt = args.get("password", "")
            resp = self.security_auditor.audit_password_strength(pwd_txt)
            self.respond(resp)

        elif intent == "ACCOUNT_DEFENSE":
            resp = self.security_auditor.get_account_defense_guide()
            self.respond(resp)

        # --- World Tech & Science RSS Reader ---
        elif intent == "READ_TECH_NEWS":
            resp = self.rss_reader.fetch_tech_news()
            self.respond(resp)

        # --- Hardware & Telemetry HUD ---
        elif intent == "HARDWARE_TELEMETRY":
            resp = self.telemetry_hud.get_hardware_telemetry()
            self.respond(resp)

        # --- Holographic Markdown Notes Engine ---
        elif intent == "CREATE_NOTE":
            ttl = args.get("title", "Stark Note")
            resp = self.md_notes.create_note(ttl)
            self.respond(resp)

        elif intent == "LIST_NOTES":
            resp = self.md_notes.list_notes()
            self.respond(resp)

        # --- Advanced Scientific Calculator ---
        elif intent == "CALCULATE_MATH":
            expr_txt = args.get("expression", "2 + 2")
            resp = self.stark_calc.calculate_expression(expr_txt)
            self.respond(resp)

        # --- Voice Speech Speed Controller ---
        elif intent == "SET_VOICE_SPEED":
            sp_m = args.get("mode", "normal")
            resp = self.speech_rate.set_voice_speed(sp_m)
            self.respond(resp)

        # --- Stark House Party Protocol ---
        elif intent == "HOUSE_PARTY":
            resp = self.house_party.trigger_house_party_protocol()
            self.respond(resp)

        # --- JioHotstar Subscription Streaming ---
        elif intent == "HOTSTAR_MODE":
            msg = f"⭐ Accessing JioHotstar Subscription Streaming, {config.USER_NAME}! Launching Hotstar portal..."
            self.respond(msg)
            import webbrowser
            webbrowser.open("https://www.hotstar.com/in/explore")

        # --- Interactive Movie Selection Prompt ---
        elif intent == "ASK_WHICH_MOVIE":
            self.awaiting_movie_title = True
            msg = f"Which movie would you like to watch, {config.USER_NAME}? Type or speak the title of the movie!"
            self.respond(msg)

        # --- Iron Man Stark Movie Mode ---
        elif intent == "MOVIE_MODE":
            msg = f"🍿 Opening JioHotstar automatically to stream Iron Man movies, {config.USER_NAME}! ⭐"
            self.respond(msg)
            import urllib.parse, webbrowser
            webbrowser.open("https://www.hotstar.com/in/search?q=Iron%20Man")

        # --- Small Floating Desktop Stark HUD ---
        elif intent == "LAUNCH_FLOATING_HUD":
            msg = f"Deploying Small Floating Stark HUD Screen, {config.USER_NAME}! Terminal closing..."
            self.respond(msg)
            mini_script = os.path.join(config.BASE_DIR, "ui", "floating_mini_hud.py")
            subprocess.Popen([sys.executable, mini_script])
            time.sleep(1.0)
            sys.exit(0)

        # --- Repulsor Targeting Lock ---
        elif intent == "REPULSOR_TARGET":
            tgt = args.get("target", "Hostile Target")
            resp = self.repulsor.lock_target(tgt)
            self.respond(resp)

        # --- Satellite Veronica Telemetry ---
        elif intent == "VERONICA_STATUS":
            resp = self.satellite_veronica.get_satellite_status()
            self.respond(resp)

        # --- Tony Stark MCU Quotes ---
        elif intent == "STARK_QUOTE":
            resp = self.stark_persona.get_stark_quote()
            self.respond(resp)

        # --- Mark LXXXV Nanotech Matrix ---
        elif intent == "NANOTECH_STATUS":
            resp = self.nanotech.get_nanotech_status()
            self.respond(resp)

        # --- Stark Terminal Arcade & Mini Games ---
        elif intent == "PLAY_TRIVIA":
            resp = self.mini_games.get_stark_trivia_question()
            self.respond(resp)

        # --- Custom System Work Modes ---
        elif intent == "ACTIVATE_MODE":
            m_name = args.get("mode", "developer mode")
            resp = self.mode_switcher.set_mode(m_name)
            self.respond(resp)

        # --- Personal Memory & Fact Vault ---
        elif intent == "REMEMBER_FACT":
            fact = args.get("fact", "")
            resp = self.memory_recall.remember_fact(fact)
            self.respond(resp)

        elif intent == "RECALL_FACTS":
            resp = self.memory_recall.recall_memories()
            self.respond(resp)

        # --- Arc Reactor Battery Telemetry ---
        elif intent == "BATTERY_STATUS":
            resp = self.battery_guard.get_battery_status()
            self.respond(resp)

        # --- Code Debugger AI ---
        elif intent == "DEBUG_CODE":
            target = args.get("target", "")
            if target.endswith(".py") or "/" in target:
                resp = self.code_debugger.debug_file(target)
            else:
                resp = self.code_debugger.debug_snippet(target)
            self.respond(resp)

        # --- Voice Model Selection ---
        elif intent == "CHANGE_VOICE":
            v_name = args.get("voice", "Daniel")
            resp = self.tts.set_voice(v_name)
            self.respond(resp)

        # --- Biometric Face Lock Security System ---
        elif intent == "ENROLL_FACE":
            resp = self.face_lock.enroll_owner_face()
            self.respond(resp)

        elif intent == "LOCK_SYSTEM":
            resp = self.face_lock.lock_system()
            self.respond(resp)

        elif intent == "UNLOCK_SYSTEM":
            resp = self.face_lock.verify_and_unlock()
            self.respond(resp)

        # --- Biometric Face Verification ---
        elif intent == "VERIFY_FACE":
            resp = self.face_recognizer.scan_and_verify_face()
            self.respond(resp)

        # --- Sticky Notes Dashboard ---
        elif intent == "STICKY_NOTE_ADD":
            content = args.get("content", "")
            resp = self.sticky_notes.add_note(content)
            self.respond(resp)

        elif intent == "STICKY_NOTE_READ":
            resp = self.sticky_notes.read_notes()
            self.respond(resp)

        elif intent == "STICKY_NOTE_CLEAR":
            resp = self.sticky_notes.clear_notes()
            self.respond(resp)

        # --- Quick App Launcher ---
        elif intent == "OPEN_APP":
            app = args.get("app_name", "")
            resp = self.quick_launcher.launch_app(app)
            self.respond(resp)

        # --- Web Article Summarizer ---
        elif intent == "SUMMARIZE_ARTICLE":
            url = args.get("url", "")
            resp = self.summarizer.summarize_article(url)
            self.respond(resp)

        # --- Hand Gesture Scroller ---
        elif intent == "START_GESTURE_SCROLL":
            resp = self.gesture_scroller.start_gesture_scrolling(duration_sec=60)
            self.respond(resp)

        elif intent == "STOP_GESTURE_SCROLL":
            resp = self.gesture_scroller.stop_gesture_scrolling()
            self.respond(resp)

        # --- Voice Calls Telephony ---
        elif intent == "MAKE_CALL":
            target = args.get("target", "")
            resp = self.caller.make_call(target)
            self.respond(resp)

        # --- WhatsApp Automation & Contacts Manager ---
        elif intent == "SAVE_CONTACT":
            c_name = args.get("name", "")
            c_phone = args.get("phone", "")
            resp = self.whatsapp.add_contact(c_name, c_phone)
            self.respond(resp)

        elif intent == "SEND_WHATSAPP":
            target = args.get("target", "")
            msg = args.get("message", "Greetings from JARVIS!")
            resp = self.whatsapp.send_whatsapp_message(target, msg)
            self.respond(resp)

        # --- Real Automation: Music, Worldwide Search & Web Portal ---
        elif intent == "PLAY_MUSIC":
            query = args.get("query", user_text)
            resp = self.web.play_music(query)
            self.respond(resp)

        elif intent == "SEARCH_WORLDWIDE":
            query = args.get("query", user_text)
            resp = self.web.search_worldwide(query)
            self.respond(resp)

        elif intent == "OPEN_WEBSITE":
            site = args.get("site", user_text)
            resp = self.web.open_popular_website(site)
            self.respond(resp)

        # --- New Productivity Modules: Email, Currency, Pomodoro, Motivation, Archiver ---
        elif intent == "WRITE_EMAIL":
            query = args.get("query", user_text)
            resp = self.email_writer.compose_email(query)
            self.respond(resp)

        elif intent == "CONVERT_CURRENCY":
            query = args.get("query", user_text)
            resp = self.currency.convert_currency(query)
            self.respond(resp)

        elif intent == "POMODORO_FOCUS":
            mins = args.get("minutes", 25)
            resp = self.pomodoro.start_focus_session(mins, callback_fn=self.respond)
            self.respond(resp)

        elif intent == "GET_MOTIVATION":
            resp = self.motivation.get_motivation()
            self.respond(resp)

        elif intent == "ZIP_FOLDER":
            folder = args.get("folder", "")
            resp = self.archiver.zip_folder(folder)
            self.respond(resp)

        # --- High-Tech Modules: File Manager, Speedtest, AI Art, Clock, Finance, Armor Vault ---
        elif intent == "ORGANIZE_DESKTOP":
            resp = self.file_mgr.organize_desktop()
            self.respond(resp)

        elif intent == "SEARCH_FILE":
            fname = args.get("filename", "")
            resp = self.file_mgr.search_file(fname)
            self.respond(resp)

        elif intent == "RUN_SPEEDTEST":
            resp = self.speedtest.run_speedtest()
            self.respond(resp)

        elif intent == "GENERATE_AI_ART":
            prompt = args.get("prompt", "")
            resp = self.art_gen.generate_ai_art(prompt)
            self.respond(resp)

        elif intent == "WORLD_CLOCK":
            city = args.get("city", "London")
            resp = self.world_clock.get_world_time(city)
            self.respond(resp)

        elif intent == "FINANCE_TICKER":
            asset = args.get("asset", "bitcoin")
            resp = self.finance.get_crypto_price(asset)
            self.respond(resp)

        elif intent == "ARMOR_VAULT":
            suit = args.get("suit", "")
            resp = self.armor_vault.get_armor_specs(suit)
            self.respond(resp)

        # --- Interactive Games & Holograms ---
        elif intent == "PLAY_MATRIX":
            self.sfx.play_beep(1200, 150)
            self.arcade.play_matrix_rain(duration_sec=4)
            self.respond("Cyber Matrix Terminal Scan Complete.")

        elif intent == "PLAY_REACTOR_GAME":
            res = self.arcade.play_arc_reactor_game()
            self.respond(res)

        elif intent == "PLAY_TRIVIA":
            res = self.arcade.play_marvel_trivia()
            self.respond(res)

        elif intent == "SHOW_HOLOGRAM":
            self.sfx.play_repulsor_sound()
            self.holo_hud.display_mark85_hologram()
            self.respond("Mark LXXXV Nanotech Suit Hologram Displayed.")

        # --- MCU Easter Eggs & Fun ---
        elif intent == "EASTER_EGG_IRONMAN":
            self.sfx.play_repulsor_sound()
            self.respond("⚡ *REPULSOR CANNONS CHARGED AT 100%!* You are Iron Man, Sir. Suit deployment confirmed!")

        elif intent == "ROAST_USER":
            roast = self.persona.get_random_roast()
            self.respond(roast)

        elif intent == "GET_JOKE":
            joke = self.fun.get_developer_joke()
            self.respond(joke)

        elif intent == "GET_MCU_QUOTE":
            quote = self.fun.get_mcu_quote()
            self.respond(quote)

        elif intent == "FLIP_COIN":
            res = self.fun.flip_coin()
            self.respond(res)

        elif intent == "ROLL_DICE":
            res = self.fun.roll_dice()
            self.respond(res)

        elif intent == "GET_FORTUNE":
            res = self.fun.fortune_teller()
            self.respond(res)

        elif intent == "DECIDE_CHOICE":
            choices = args.get("choices", "")
            res = self.fun.decide_choice(choices)
            self.respond(res)

        # --- Persona Switcher ---
        elif intent == "SWITCH_PERSONA":
            p_name = args.get("persona", "JARVIS")
            res = self.persona.set_personality(p_name)
            self.respond(res)

        # --- Autonomous Goal Planner ---
        elif intent == "AUTONOMOUS_GOAL":
            goal = args.get("goal", user_text)
            self.respond(f"Autonomous multi-step planning engaged for: '{goal}'")
            results = self.agent.decompose_and_execute(goal)
            self.respond(f"Autonomous Execution Summary:\n" + "\n".join(results))

        # --- Security & System Protocols ---
        elif intent == "SECURITY_AUDIT":
            resp = self.security.run_security_audit()
            self.respond(resp)

        elif intent == "TRIGGER_PROTOCOL":
            protocol = args.get("protocol", "house party")
            resp = self.security.trigger_protocol(protocol)
            self.respond(resp)

        elif intent == "NETWORK_INTEL":
            resp = self.network.get_public_ip_and_location()
            self.respond(resp)

        elif intent == "ARC_REACTOR_STATUS":
            resp = self.smart_home.get_arc_reactor_status()
            self.respond(resp)

        elif intent == "SET_LIGHTING":
            theme = args.get("theme", "Arc Blue")
            resp = self.smart_home.set_ambient_lighting(theme)
            self.respond(resp)

        elif intent == "RUN_TERMINAL_CMD":
            cmd = args.get("command", "")
            resp = self.dev_tools.run_terminal_command(cmd)
            self.respond(resp)

        elif intent == "CREATE_PROJECT":
            p_name = args.get("project_name", "stark_project")
            resp = self.dev_tools.create_pycharm_boilerplate(p_name)
            self.respond(resp)

        elif intent == "GIT_STATUS":
            resp = self.dev_tools.check_git_status()
            self.respond(resp)

        elif intent == "SYSTEM_STATS":
            stats = self.sys_control.get_system_stats()
            self.hud.print_hud_status(stats, "ONLINE" if self.brain.is_ollama_online else "OFFLINE INTENT BRAIN")
            resp = (
                f"System Telemetry, {config.USER_NAME}: CPU Load is at {stats['cpu']}%, "
                f"RAM memory usage is {stats['ram_percent']}%, Battery level is {stats['battery']}."
            )
            self.respond(resp)

        elif intent == "SET_VOLUME":
            action = args.get("action", "up")
            resp = self.sys_control.adjust_volume(action)
            self.respond(resp)

        elif intent == "TAKE_SCREENSHOT":
            resp = self.sys_control.take_screenshot()
            self.respond(resp)

        elif intent == "CAMERA_SNAP":
            resp = self.vision.capture_photo()
            self.respond(resp)

        elif intent == "GET_WEATHER":
            city = args.get("city", "London")
            resp = self.news_weather.get_weather(city)
            self.respond(resp)

        elif intent == "GET_NEWS":
            resp = self.news_weather.get_news_headlines()
            self.respond(resp)

        elif intent == "WIKIPEDIA_SEARCH":
            query = args.get("query", "")
            resp = self.web.search_wikipedia(query)
            self.respond(resp)

        elif intent == "WEB_SEARCH":
            query = args.get("query", "")
            resp = self.web.search_duckduckgo(query)
            self.respond(resp)

        elif intent == "GET_TIME":
            resp = self.utilities.get_current_time()
            self.respond(resp)

        elif intent == "GET_DATE":
            resp = self.utilities.get_current_date()
            self.respond(resp)

        elif intent == "CALCULATE":
            expr = args.get("expression", "")
            resp = self.utilities.calculate(expr)
            self.respond(resp)

        elif intent == "ADD_NOTE":
            content = args.get("content", "")
            resp = self.sticky_notes.add_note(content)
            self.respond(resp)

        elif intent == "READ_NOTES":
            resp = self.sticky_notes.read_notes()
            self.respond(resp)

        elif intent == "SET_TIMER":
            seconds = args.get("seconds", 10)
            label = args.get("label", "Timer")
            resp = self.utilities.set_timer(seconds, label, callback_fn=self.respond)
            self.respond(resp)

        else:
            # Fallback to local LLM conversational brain
            llm_resp = self.brain.generate_response(user_text)
            self.respond(llm_resp)

        self.memory.add_interaction(user_text, "")
        return True

    def run(self):
        """Primary interactive event loop."""
        self.initialize_system()
        
        self.hud.print_menu_guide()

        while self.is_running:
            try:
                if self.input_mode == "voice":
                    # Standby mode: Passively wait for 'FRIDAY', double clap 👏, or 'Daddy's Home'
                    wake, wake_type = self.stt.listen_for_wakeword()
                    if not wake:
                        continue

                    if wake_type == "DADDYS_HOME":
                        self.sfx.play_arc_startup()
                        self.respond(f"Wake up, Daddy's home! Welcome back, {config.USER_NAME}! All Mark LXXXV systems online and ready for deployment.")
                    elif wake_type == "CLAP":
                        self.sfx.play_arc_startup()
                        self.respond(f"Double clap signal captured, {config.USER_NAME}! Voice sensors active. Speak your directive.")
                    else:
                        self.respond(f"Yes {config.USER_NAME}, I am listening. Speak your directive.")
                    
                    input_text = self.stt.listen(timeout=6)
                    if not input_text:
                        self.respond("No voice command captured. Microphone turned off.")
                        print(f"[🔴 MIC TURNING OFF / RETURNING TO STANDBY 🔒]")
                        continue
                else:
                    input_text = input(f"\n[{self.persona.current_personality} Directive Input]: ")
                    clean_input = input_text.lower().strip()
                    if clean_input in ["friday", "hey friday", "voice mode", "activate voice", "mic on", "daddy's home", "daddys home"]:
                        self.input_mode = "voice"
                        self.respond(f"Voice standby mode engaged, {config.USER_NAME}. Say 'FRIDAY', clap hands 👏, or say 'Daddy\'s Home' anytime to turn on microphone.")
                        continue

                keep_going = self.process_command(input_text)
                print(f"[🔴 MIC TURNING OFF / RETURNING TO STANDBY 🔒]")
                if not keep_going:
                    self.is_running = False
                    break
            except (KeyboardInterrupt, EOFError):
                print("\n[JARVIS] Session interrupted by user. Exiting...")
                self.is_running = False
                self.shutdown_cleanup()
                break

if __name__ == "__main__":
    if "--mcp-server" in sys.argv:
        from mcp_server.run_mcp_server import start_server
        start_server()
    elif "--voice-agent" in sys.argv:
        import asyncio
        from agent.voice_agent import LiveKitVoicePipelineAgent
        agent = LiveKitVoicePipelineAgent()
        asyncio.run(agent.start_voice_session())
    else:
        app = JarvisAssistant()
        app.run()
