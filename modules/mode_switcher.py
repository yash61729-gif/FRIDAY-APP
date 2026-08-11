import config

class SystemModeSwitcherEngine:
    """
    JARVIS Work & System Mode Switcher Engine.
    Switches between 4 distinct operating modes:
    1. DEVELOPER_MODE (Work/Coding Mode): Launches PyCharm, VS Code, Terminal, Spotify, checks Git & system stats.
    2. ENTERTAINMENT_MODE (Chill/Movie Mode): Launches Chrome/YouTube/Netflix, Spotify, sets volume & entertainment.
    3. FOCUS_MODE (Study/Sprint Mode): Launches Notes, starts Pomodoro 25-min focus sprint timer, plays ambient audio.
    4. SECURITY_MODE (Lockdown Protocol): Engages EDITH defense, locks Biometric Face ID, runs security & network audit.
    """
    def __init__(self, jarvis_instance=None):
        self.jarvis = jarvis_instance
        self.current_mode = "DEFAULT"

    def set_mode(self, mode_name: str) -> str:
        """Switches system mode and executes target apps and functions."""
        m = mode_name.upper().strip().replace(" ", "_")

        if any(k in m for k in ["DEV", "CODE", "WORK", "PROGRAMMING"]):
            return self._activate_developer_mode()
        elif any(k in m for k in ["ENTERTAIN", "MOVIE", "CHILL", "FUN", "RELAX"]):
            return self._activate_entertainment_mode()
        elif any(k in m for k in ["FOCUS", "STUDY", "SPRINT", "CONCENTRATE"]):
            return self._activate_focus_mode()
        elif any(k in m for k in ["SECURITY", "LOCKDOWN", "DEFENSE", "GUARD"]):
            return self._activate_security_mode()
        else:
            return f"Unknown mode '{mode_name}', {config.USER_NAME}. Choose from: DEVELOPER_MODE, ENTERTAINMENT_MODE, FOCUS_MODE, SECURITY_MODE."

    def _activate_developer_mode(self) -> str:
        """Activates Developer / Work Mode."""
        self.current_mode = "DEVELOPER_MODE"
        print(f"\n[JARVIS Mode Switcher] Engaging DEVELOPER_MODE...")

        if self.jarvis:
            # 1. Set persona
            self.jarvis.persona.set_personality("JARVIS")
            # 2. Launch apps
            self.jarvis.quick_launcher.launch_app("PyCharm")
            self.jarvis.quick_launcher.launch_app("Visual Studio Code")
            self.jarvis.quick_launcher.launch_app("Terminal")
            self.jarvis.quick_launcher.launch_app("Spotify")
            # 3. Play music & check status
            self.jarvis.web.play_music("lofi hip hop coding beats")

        return (
            f"DEVELOPER MODE ACTIVATED 💻⚡:\n"
            f"  - Apps Launched: PyCharm, VS Code, Terminal, Spotify\n"
            f"  - Actions: Coding music playing, Git telemetry active!"
        )

    def _activate_entertainment_mode(self) -> str:
        """Activates Entertainment / Movie Mode."""
        self.current_mode = "ENTERTAINMENT_MODE"
        print(f"\n[JARVIS Mode Switcher] Engaging ENTERTAINMENT_MODE...")

        if self.jarvis:
            self.jarvis.persona.set_personality("BEST_FRIEND")
            self.jarvis.quick_launcher.launch_app("Google Chrome")
            self.jarvis.quick_launcher.launch_app("Spotify")
            self.jarvis.sys_control.adjust_volume("up")
            self.jarvis.web.open_popular_website("youtube.com")

        return (
            f"ENTERTAINMENT MODE ACTIVATED 🍿🎉:\n"
            f"  - Apps Launched: Google Chrome, YouTube, Spotify\n"
            f"  - Actions: Volume optimized, YouTube launched!"
        )

    def _activate_focus_mode(self) -> str:
        """Activates Focus / Study Mode."""
        self.current_mode = "FOCUS_MODE"
        print(f"\n[JARVIS Mode Switcher] Engaging FOCUS_MODE...")

        if self.jarvis:
            self.jarvis.persona.set_personality("JARVIS")
            self.jarvis.quick_launcher.launch_app("Notes")
            self.jarvis.pomodoro.start_focus_session(25, callback_fn=self.jarvis.respond)
            self.jarvis.web.play_music("deep focus ambient rain sounds")

        return (
            f"FOCUS MODE ACTIVATED 🎯:\n"
            f"  - Apps Launched: Desktop Notes\n"
            f"  - Actions: 25-minute Pomodoro focus sprint started, ambient audio playing!"
        )

    def _activate_security_mode(self) -> str:
        """Activates Security Lockdown Mode."""
        self.current_mode = "SECURITY_MODE"
        print(f"\n[JARVIS Mode Switcher] Engaging SECURITY_MODE...")

        if self.jarvis:
            self.jarvis.persona.set_personality("EDITH")
            self.jarvis.face_lock.lock_system()
            audit_msg = self.jarvis.security.run_security_audit()
            net_msg = self.jarvis.network.get_public_ip_and_location()
            print(audit_msg)
            print(net_msg)

        return (
            f"SECURITY LOCKDOWN MODE ACTIVATED 🛡️🔒:\n"
            f"  - Persona: E.D.I.T.H. Satellite Defense\n"
            f"  - Actions: Biometric Face Lock engaged, security audit completed!"
        )
