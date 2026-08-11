import datetime
import config

try:
    import pyfiglet
    PYFIGLET_AVAILABLE = True
except ImportError:
    PYFIGLET_AVAILABLE = False

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.layout import Layout
    from rich.text import Text
    from rich import box
    from rich.progress import Progress, BarColumn, TextColumn
    from rich.align import Align
    from rich.table import Table
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

class TerminalHUD:
    """
    Ultra-Futuristic Stark Mark LXXXV Cyber-Holographic Terminal HUD.
    Features PyFiglet custom ASCII fonts, glowing neon accents, and high-impact designs!
    """
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None

    def display_banner(self):
        """Prints crisp, glowing F.R.I.D.A.Y. Cyber-Holographic ASCII Font Header."""
        if PYFIGLET_AVAILABLE:
            try:
                fig = pyfiglet.Figlet(font='slant')
                banner_text = fig.renderText("F.R.I.D.A.Y.")
            except Exception:
                banner_text = r"""
 ◢◤  ███████╗██████╗ ██╗██████╗  █████╗ ██╗    ██╗  ◥◣
 ◢◤  ██╔════╝██╔══██╗██║██╔══██╗██╔══██╗╚██╗  ██╔╝  ◥◣
 ◢◤  █████╗  ██████╔╝██║██║  ██║███████║ ╚██╗██╔╝   ◥◣
 ◢◤  ██╔══╝  ██╔══██╗██║██║  ██║██╔══██║  ╚████╔╝    ◥◣
 ◢◤  ██║     ██║  ██║██║██████╔╝██║  ██║   ╚██╔╝     ◥◣
 ◢◤  ╚═╝     ╚═╝  ╚═╝╚═╝╚═════╝ ╚═╝  ╚═╝    ╚═╝      ◥◣
                """
        else:
            banner_text = r"""
 ◢◤  ███████╗██████╗ ██╗██████╗  █████╗ ██╗    ██╗  ◥◣
 ◢◤  ██╔════╝██╔══██╗██║██╔══██╗██╔══██╗╚██╗  ██╔╝  ◥◣
 ◢◤  █████╗  ██████╔╝██║██║  ██║███████║ ╚██╗██╔╝   ◥◣
 ◢◤  ██╔══╝  ██╔══██╗██║██║  ██║██╔══██║  ╚████╔╝    ◥◣
 ◢◤  ██║     ██║  ██║██║██████╔╝██║  ██║   ╚██╔╝     ◥◣
 ◢◤  ╚═╝     ╚═╝  ╚═╝╚═╝╚═════╝ ╚═╝  ╚═╝    ╚═╝      ◥◣
            """

        subtitle = "  [ 🌀 STARK INDUSTRIES MARK LXXXV SUPREME INTELLIGENCE v5.5 🌀 ]"
        combined_banner = f"{banner_text}\n{subtitle}"

        if self.console:
            panel = Panel(
                Align.center(Text(combined_banner, style="bold cyan")),
                title="[bold gold1]★ F.R.I.D.A.Y. MARK LXXXV HOLOGRAPHIC MATRIX ★[/bold gold1]",
                subtitle="[bold bright_magenta]❖ ARC REACTOR CORE: ONLINE 100% | VOICE ACTIVATED ❖[/bold bright_magenta]",
                border_style="bright_cyan",
                box=box.DOUBLE,
                padding=(0, 2)
            )
            self.console.print(panel)
        else:
            print("\n=======================================================")
            print("  ★ F.R.I.D.A.Y. MARK LXXXV STARK MATRIX v5.5 ★        ")
            print("=======================================================\n")

    def print_hud_status(self, stats: dict, brain_status: str = "ONLINE"):
        """Displays crisp, real-time hardware status panel with glowing telemetry metrics."""
        if not self.console:
            print(f"[STATUS] CPU: {stats['cpu']}% | RAM: {stats['ram_percent']}% | Battery: {stats['battery']} | Brain: {brain_status}")
            return

        table = Table(show_header=True, header_style="bold gold1", expand=True, border_style="cyan", box=box.ROUNDED)
        table.add_column("⚡ Subsystem Metric", style="bold white", width=24)
        table.add_column("📊 Telemetry Value", style="bold bright_cyan")
        table.add_column("🟢 Matrix Status", style="bold bright_green")

        cpu_val = stats['cpu']
        cpu_color = "bright_green" if cpu_val < 50 else ("yellow" if cpu_val < 80 else "bright_red")
        table.add_row("Core CPU Processor", f"[{cpu_color}]{cpu_val}% Load[/{cpu_color}]", "[bright_green]● Nominal[/bright_green]")
        
        table.add_row("Quantum RAM Memory", f"{stats['ram_used_gb']} / {stats['ram_total_gb']} GB ({stats['ram_percent']}%)", "[bright_green]● Optimal[/bright_green]")
        table.add_row("NVMe Storage Matrix", f"{stats['disk_percent']}% Disk Used", "[bright_green]● Operational[/bright_green]")
        table.add_row("Arc Power Cell", f"{stats['battery']}", "[bright_cyan]⚡ Charged[/bright_cyan]")
        table.add_row("Stark Neural Brain", f"[gold1]{brain_status}[/gold1]", "[bright_green]● 100% Operational[/bright_green]")

        panel = Panel(table, title="[bold bright_yellow]⚡ REAL-TIME SYSTEM TELEMETRY HUD[/bold bright_yellow]", border_style="bright_cyan", box=box.ROUNDED)
        self.console.print(panel)

    def print_jarvis_response(self, text: str):
        """Prints F.R.I.D.A.Y. output in sleek, glowing cyber-holographic panel."""
        if self.console:
            now_str = datetime.datetime.now().strftime("%H:%M:%S")
            panel = Panel(
                Text(text, style="bold bright_white"),
                title=f"[bold gold1]✦ {config.ASSISTANT_NAME} ✦[/bold gold1]",
                subtitle=f"[dim bright_cyan]T+{now_str}[/dim bright_cyan]",
                border_style="bright_cyan",
                box=box.ROUNDED,
                padding=(1, 2)
            )
            self.console.print(panel)
        else:
            print(f"\n[{config.ASSISTANT_NAME}]: {text}\n")

    def print_user_prompt(self, text: str):
        """Prints user input in styled cyber directive card."""
        if self.console:
            panel = Panel(
                Text(text, style="bold bright_yellow"),
                title=f"[bold bright_cyan]◈ {config.USER_NAME} DIRECTIVE ◈[/bold bright_cyan]",
                border_style="gold1",
                box=box.ROUNDED,
                padding=(0, 2)
            )
            self.console.print(panel)
        else:
            print(f"\n[{config.USER_NAME}]: {text}")

    def print_system_log(self, level: str, message: str):
        """Prints styled system logs with neon tags."""
        if not self.console:
            print(f"[{level.upper()}] {message}")
            return

        level_colors = {
            "INFO": "bright_cyan",
            "SUCCESS": "bright_green",
            "WARNING": "bright_yellow",
            "ERROR": "bright_red",
            "STARK": "gold1"
        }
        color = level_colors.get(level.upper(), "white")
        self.console.print(f"[{color}]⚡ [{level.upper()}] {message}[/{color}]")

    def print_menu_guide(self):
        """Prints custom system work modes in a styled matrix table."""
        if not self.console:
            return

        table = Table(show_header=True, header_style="bold gold1", expand=True, border_style="cyan", box=box.ROUNDED)
        table.add_column("✦ Custom Work Mode Directive", style="bold bright_cyan", width=32)
        table.add_column("🚀 Matrix Action Execution", style="bold white")

        table.add_row("activate developer mode", "Launches PyCharm, VS Code, Terminal & Coding Beats!")
        table.add_row("activate entertainment mode", "Launches Chrome, YouTube, Spotify & optimizes volume!")
        table.add_row("activate focus mode", "Launches Notes, starts 25-min Pomodoro & ambient audio!")
        table.add_row("activate security mode", "Engages EDITH defense, locks Face ID & runs security audit!")

        panel = Panel(table, title="[bold gold1]★ STARK INDUSTRIES MARK LXXXV CUSTOM DIRECTIVES ★[/bold gold1]", border_style="bright_cyan", box=box.ROUNDED)
        self.console.print(panel)
