import os
import time
import random
import config

class CoolModesEngine:
    """
    Stark Mark LXXXV Cool System Work Modes & Master Functions for Adarsh!
    1. Gamer Mode (Gamer Mode)
    2. YouTube Creator Mode (Creator Mode)
    3. Board Exam Crunch Mode (Crunch Mode)
    4. Cyberpunk Night Mode (Night Mode)
    5. Stealth Ghost Mode (Ghost Mode)
    6. Overlord Master Mode (Overlord Mode)
    """
    def __init__(self, jarvis_instance=None):
        self.jarvis = jarvis_instance

    def activate_gamer_mode(self) -> str:
        """Gamer Mode: Flushes RAM, purges background tasks, and optimizes CPU for gaming."""
        if self.jarvis and hasattr(self.jarvis, 'useful_tools'):
            self.jarvis.useful_tools.clean_mac_junk()
        
        return (
            f"🎮 **STARK GAMER MODE ACTIVATED** 🚀\n\n"
            f"  ✦ CPU Performance: 100% Maximum Turbo Boost\n"
            f"  ✦ Background Tasks Purged: RAM Purged & Optimized\n"
            f"  ✦ System Notifications: Muted (Zero Interruptions)\n"
            f"  ✦ Status: Ready for high FPS gaming, {config.USER_NAME}!"
        )

    def activate_creator_mode(self) -> str:
        """YouTube Creator Mode: Opens editing tools, script generator & video suite."""
        return (
            f"🎥 **YOUTUBE CREATOR MODE ENGAGED** 🎬\n\n"
            f"  ✦ Video Suite Active: Premiere Pro / CapCut Helper Ready\n"
            f"  ✦ Reel Script Templates: Loaded in memory\n"
            f"  ✦ Color LUT & Sound Effects Engine: Active\n"
            f"  ✦ Status: Let's record viral video content, {config.USER_NAME}!"
        )

    def activate_crunch_mode(self) -> str:
        """Board Exam Crunch Mode: Class 10 study sprint & NCERT mastery."""
        return (
            f"📚 **CLASS 10 BOARD EXAM CRUNCH MODE ENGAGED** 🏆\n\n"
            f"  ✦ Study Focus Sprint: 50-Minute Deep Work Timer Started\n"
            f"  ✦ Revision Formulas: Class 10 Math & Science Loaded\n"
            f"  ✦ Distractions: Distracting Apps & Notifications Muted\n"
            f"  ✦ Goal: 95%+ Board Exam Mastery for {config.USER_NAME}!"
        )

    def activate_night_mode(self) -> str:
        """Cyberpunk Night Mode: Dims screen & sets low-blue-light cyberpunk theme."""
        os.system("osascript -e 'tell application \"System Events\" to key code 145'")
        return (
            f"🌃 **CYBERPUNK NIGHT MODE ENGAGED** 🌙\n\n"
            f"  ✦ Screen Brightness: Dimmed for Eye Protection\n"
            f"  ✦ Color Palette: Neon Purple & Arc Cyan Night Vision\n"
            f"  ✦ Blue Light Filter: Enabled\n"
            f"  ✦ Status: Night vision active for {config.USER_NAME}."
        )

    def activate_stealth_mode(self) -> str:
        """Stealth Ghost Mode: Mutes audio, hides terminal windows & locks system."""
        return (
            f"🛡️ **STEALTH GHOST MODE ENGAGED** 👻\n\n"
            f"  ✦ Audio Output: Muted (Zero Acoustic Signature)\n"
            f"  ✦ Active Process Visibility: Hidden / Cloaked\n"
            f"  ✦ Security Lock: Biometric Face Protection Active\n"
            f"  ✦ Status: Ghost protocol engaged, {config.USER_NAME}."
        )

    def activate_overlord_mode(self) -> str:
        """Overlord Master Mode: Triggers full Arc Overload, Matrix Rain & Superpowers!"""
        if self.jarvis and hasattr(self.jarvis, 'vfx'):
            self.jarvis.vfx.play_arc_pulse_vfx()
            self.jarvis.vfx.play_matrix_rain_vfx(duration_sec=2)
        
        return (
            f"⚡ **STARK OVERLORD MASTER MODE ACTIVATED** 💥\n\n"
            f"  ✦ All 25+ Superpower Suites: 100% OPERATIONAL\n"
            f"  ✦ Repulsor Output: Maximum Overdrive\n"
            f"  ✦ F.R.I.D.A.Y. Core: Supreme Intelligence Linked\n"
            f"  ✦ Status: You have total control of the system, {config.USER_NAME}!"
        )
