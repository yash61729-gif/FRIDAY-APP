import sys
import time
import random
import config

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.align import Align
    from rich import box
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

class TerminalVFXEngine:
    """
    Stark Mark LXXXV Cyberpunk VFX & Terminal Animation System.
    Powers Matrix rain, glowing Arc Reactor energy pulses, and nanotech assembly VFX!
    """
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None

    def play_matrix_rain_vfx(self, duration_sec: int = 3):
        """Simulates glowing green Matrix digital rain animation in terminal."""
        if not self.console:
            print("[VFX] Matrix Digital Rain Engaged...")
            return

        chars = "0101010101010101ABCDEFXYZ$#@!&*%"
        start = time.time()
        print("\n")
        while time.time() - start < duration_sec:
            line = "".join(random.choice(chars) for _ in range(65))
            self.console.print(f"[bold bright_green]  {line}[/bold bright_green]")
            time.sleep(0.08)
        print("\n")

    def play_arc_pulse_vfx(self):
        """Renders animated pulsing Arc Reactor energy core."""
        frames = [
            ("⚡ STARK ARC CORE: CHARGING [ 25% ] ⚡", "cyan"),
            ("🌀 STARK ARC CORE: CHARGING [ 60% ] 🌀", "bright_blue"),
            ("✨ STARK ARC CORE: CHARGING [ 90% ] ✨", "gold1"),
            ("💥 ARC REACTOR CORE 100% MAXIMUM OVERLOAD 💥", "bright_cyan")
        ]
        
        for msg, color in frames:
            if self.console:
                panel = Panel(
                    Align.center(Text(msg, style=f"bold {color}")),
                    border_style=color,
                    box=box.DOUBLE
                )
                self.console.print(panel)
            else:
                print(f"[{color.upper()}] {msg}")
            time.sleep(0.35)

    def play_nanotech_assembly_vfx(self):
        """Simulates Iron Man Mark LXXXV nanotech armor deployment VFX."""
        steps = [
            "🛡️ [STAGE 1]: Deploying Nanotech Legs & boots...",
            "🛡️ [STAGE 2]: Chest Plate & Arc Reactor Locking...",
            "🛡️ [STAGE 3]: Gauntlet Repulsors Energized...",
            "👑 [STAGE 4]: Mark LXXXV Helmet Sealed & HUD Live!"
        ]
        print("\n")
        for step in steps:
            if self.console:
                self.console.print(f"[bold gold1]✦ {step}[/bold gold1]")
            else:
                print(step)
            time.sleep(0.4)
        print("\n")
