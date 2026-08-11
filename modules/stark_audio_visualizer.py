import time
import random
import config

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.align import Align
    from rich.text import Text
    from rich import box
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

class StarkArcReactorVisualizer:
    """
    Stark Industries Mark LXXXV Holographic Arc Reactor Core.
    Displays glowing cyan/gold energy core pulses and telemetry stats!
    """
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None

    def render_arc_reactor(self) -> str:
        """Renders glowing Arc Reactor core pulse in terminal."""
        frames = [
            r"""
                  ⚡ ARC REACTOR MARK LXXXV ⚡
                      .---.
                    /       \
                   |  (⚡)   |   [ CORE PULSE: 98.4% ]
                    \       /
                      '---'
            """,
            r"""
                  🌀 ARC REACTOR MARK LXXXV 🌀
                     .=====.
                   /  .---.  \
                  |  | (🌀) |  |  [ CORE PULSE: 100.0% ]
                   \  '---'  /
                     '====='
            """
        ]
        
        if self.console:
            panel = Panel(
                Align.center(Text(random.choice(frames), style="bold bright_cyan")),
                title="[bold gold1]★ STARK ARC REACTOR POWER CELL ★[/bold gold1]",
                subtitle="[bold bright_magenta]❖ FREQUENCY: 1.21 GW | ZERO ANOMALIES ❖[/bold bright_magenta]",
                border_style="bright_cyan",
                box=box.DOUBLE,
                padding=(1, 2)
            )
            self.console.print(panel)
            return f"Arc Reactor Core operating at 100% efficiency, {config.USER_NAME}! Energy matrix nominal."
        else:
            print(random.choice(frames))
            return f"Arc Reactor Core operating at 100% efficiency, {config.USER_NAME}."
