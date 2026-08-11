import time
import random
import config

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.text import Text
    from rich.align import Align
    from rich.table import Table
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

class HolographicHUD:
    """
    Ultimate Iron Man Mark 85 Holographic HUD Dashboard for J.A.R.V.I.S.
    Features dynamic suit telemetry, active arc reactor pulse, and neon color themes.
    """
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None

    def display_mark85_hologram(self):
        """Displays glowing Iron Man Mark LXXXV Suit HUD Diagram."""
        hologram_art = r"""
        .----------------------------------------------------.
        |         ✦ MARK LXXXV NANOTECH SUIT MATRIX ✦        |
        |----------------------------------------------------|
        |        [ HEAD ]   -> HUD Visual Sensors 100%       |
        |      /  \  ||  / \ -> Repulsor Cannons Charging    |
        |     |   CHEST CORE |-> Arc Reactor: 100% NOMINAL   |
        |      \  /  ||  \ / -> Nanotech Shielding Active    |
        |        [ LEGS ]   -> Flight Thrusters Ready        |
        '----------------------------------------------------'
        """
        if self.console:
            panel = Panel(
                Align.center(Text(hologram_art, style="bold bright_cyan")),
                title="[bold yellow]⚡ STARK HOLOGRAPHIC DIAGNOSTIC DISPLAY ⚡[/bold yellow]",
                border_style="magenta",
                padding=(0, 1)
            )
            self.console.print(panel)
        else:
            print(hologram_art)

    def pulse_arc_reactor_animation(self):
        """Animates dynamic glowing Arc Reactor Core Pulse!"""
        pulses = [
            " [ ⚡ ARC REACTOR POWER:  25% | █░░░░░░░░░ ] ",
            " [ ⚡ ARC REACTOR POWER:  50% | ████░░░░░░ ] ",
            " [ ⚡ ARC REACTOR POWER:  75% | ███████░░░ ] ",
            " [ ⚡ ARC REACTOR POWER: 100% | ██████████ ] MAX NOMINAL!"
        ]
        if self.console:
            for p in pulses:
                self.console.print(Align.center(Text(p, style="bold gold1")))
                time.sleep(0.08)
        else:
            for p in pulses:
                print(p)
                time.sleep(0.08)
