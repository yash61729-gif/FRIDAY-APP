import os
import time
import atexit
import random
import subprocess
import config

# === HARD-CODED ABSOLUTE PATHS TO ALL VERIFIED WORKING AUDIO FILES ===
AUDIO_DIR = os.path.abspath(os.path.join(config.BASE_DIR, "data"))
TRACKS = {
    "back_in_black":          os.path.join(AUDIO_DIR, "back_in_black_full.mp3"),
    "iron_man_theme":         os.path.join(AUDIO_DIR, "iron_man_theme.m4a"),
    "they_dont_care_about_us": os.path.join(AUDIO_DIR, "they_dont_care_about_us.m4a"),
    "avengers_theme":         os.path.join(AUDIO_DIR, "avengers_theme.m4a"),
    "sailor_song":            os.path.join(AUDIO_DIR, "sailor_song.m4a"),
}

class SoundEffectsEngine:
    """
    Stark Audio Engine — hardcoded paths, zero abstraction, guaranteed playback.
    """
    def __init__(self):
        self._process = None
        self.current_song_name = "None"
        atexit.register(self.stop_audio)

    def play_beep(self, frequency=800, duration_ms=150):
        pass  # Skip beeps — they interfere with audio

    def play_repulsor_sound(self):
        pass

    def play_arc_startup(self):
        """Plays a random shuffled startup theme."""
        self.play_random_startup_theme()

    def stop_audio(self):
        """Kill ALL afplay processes."""
        try:
            if self._process and self._process.poll() is None:
                self._process.kill()
                self._process = None
        except Exception:
            pass
        os.system("killall afplay 2>/dev/null")

    def stop_iron_man_theme(self):
        self.stop_audio()

    def _play(self, filepath: str):
        """Raw afplay launcher. Kills existing, starts new."""
        self.stop_audio()
        time.sleep(0.2)
        if not os.path.exists(filepath):
            print(f"[⚠️ AUDIO]: File missing: {filepath}")
            return
        try:
            self._process = subprocess.Popen(
                ["/usr/bin/afplay", "-v", "0.3", filepath],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )
            print(f"[🔊 AUDIO PLAYING]: PID={self._process.pid} | {os.path.basename(filepath)}")
        except Exception as e:
            print(f"[⚠️ AUDIO ERROR]: {e}")

    def shuffle_music(self, volume=1.0) -> str:
        """Shuffles to a new random track."""
        return self.play_random_startup_theme()

    def play_random_startup_theme(self, volume=1.0) -> str:
        """Picks a random track and plays it."""
        choices = [
            ("🎸 AC/DC 'Back in Black'",              TRACKS["back_in_black"]),
            ("🤘 Iron Man Theme",                      TRACKS["iron_man_theme"]),
            ("🎵 MJ 'They Don't Care About Us'",       TRACKS["they_dont_care_about_us"]),
            ("🦸 Avengers MCU Theme",                  TRACKS["avengers_theme"]),
            ("⛵ Sailor Song",                         TRACKS["sailor_song"]),
        ]
        name, path = random.choice(choices)
        self.current_song_name = name
        print(f"[🔊 NOW PLAYING]: {name}")
        self._play(path)
        return f"🎵 **NOW PLAYING**: '{name}'!"

    def play_sailor_song_focus(self, volume=1.0):
        """Plays Sailor Song for Focus Mode — HARD-CODED PATH."""
        path = TRACKS["sailor_song"]
        self.current_song_name = "⛵ Sailor Song"
        print(f"[🔊 FOCUS MODE]: ⛵ Sailor Song")
        self._play(path)
