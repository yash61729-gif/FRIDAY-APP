import sys
import time
import random
import config

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.progress import track
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False

class StarkArcadeGames:
    """
    Interactive Terminal Arcade & Holographic Simulators for J.A.R.V.I.S.
    Includes Arc Reactor Stabilization Game, Cyberpunk Matrix Rain, and Marvel Tech Trivia.
    """
    def __init__(self):
        self.console = Console() if RICH_AVAILABLE else None

    def play_matrix_rain(self, duration_sec: int = 4):
        """Runs glowing Green Matrix Cyber Hack animation in terminal!"""
        print("\n[INITIATING CYBER HACKER MATRIX SIMULATION... Press Ctrl+C to stop]\n")
        chars = "010101010101ABCDEFGHJKLMNPQRSTUVWXYZ#$@%&*"
        end_time = time.time() + duration_sec
        try:
            while time.time() < end_time:
                line = "".join(random.choice(chars) if random.random() > 0.4 else " " for _ in range(80))
                if self.console:
                    self.console.print(line, style="bold green")
                else:
                    print(line)
                time.sleep(0.04)
        except KeyboardInterrupt:
            pass
        print("\n[CYBER MATRIX SCAN COMPLETE: System Firewall 100% Penetrated] 🟩\n")

    def play_arc_reactor_game(self):
        """Interactive Arc Reactor Core Stabilization Mini-Game!"""
        print("\n" + "="*60)
        print(" ☢️ ARC REACTOR CORE OVERDRIVE MINI-GAME ☢️")
        print(" Balance reactor temperature between 500°C and 900°C!")
        print(" Commands: 'cool' (lower temp), 'boost' (raise power), 'steady' (hold)")
        print("="*60 + "\n")

        core_temp = 750
        core_power = 80
        turns = 5
        score = 0

        for round_num in range(1, turns + 1):
            temp_change = random.randint(-120, 150)
            core_temp += temp_change
            print(f"--- ROUND {round_num}/{turns} ---")
            print(f"🌡️ Core Temperature: {core_temp}°C | ⚡ Output Power: {core_power}%")

            if core_temp > 950:
                print("💥 CRITICAL OVERHEAT DETECTED! Core Meltdown triggered!")
                return "GAME OVER: Arc Reactor Core Overheated!"
            elif core_temp < 400:
                print("❄️ CORE FROZEN! Arc Reactor power output dropped to zero!")
                return "GAME OVER: Arc Reactor Frozen!"

            action = input("Enter Action [cool / boost / steady]: ").strip().lower()
            if action == "cool":
                core_temp -= 180
                print("🧊 Inserting Palladium Cooling Rods... Temperature dropped!")
            elif action == "boost":
                core_temp += 140
                core_power += 15
                print("⚡ Injecting Vibro-Energy... Power Output boosted!")
            else:
                print("⚖️ Holding core output steady...")

            score += 100

        print(f"\n🎉 VICTORY! You successfully stabilized the Arc Reactor! Final Score: {score} pts!\n")
        return f"Arc Reactor Stabilization Victory! Score: {score} points, {config.USER_NAME}."

    def play_marvel_trivia(self) -> str:
        """Interactive Marvel & Tech Quiz Master."""
        questions = [
            {
                "q": "What is the name of Tony Stark's AI assistant in Iron Man 1?",
                "options": ["A) FRIDAY", "B) JARVIS", "C) EDITH", "D) KAREN"],
                "ans": "B"
            },
            {
                "q": "What metal powers Captain America's shield and Vision's body?",
                "options": ["A) Adamantium", "B) Vibranium", "C) Titanium", "D) Uru"],
                "ans": "B"
            },
            {
                "q": "What element did Tony Stark synthesize in Iron Man 2 to replace palladium?",
                "options": ["A) Badassium", "B) Vibranium", "C) Tesseract Energy", "D) Kryptonite"],
                "ans": "A"
            }
        ]

        score = 0
        print("\n🧠 --- STARK TECH & MARVEL TRIVIA --- 🧠\n")
        for idx, item in enumerate(questions, 1):
            print(f"Question {idx}: {item['q']}")
            for opt in item["options"]:
                print(f"  {opt}")
            ans = input("Your Answer (A/B/C/D): ").strip().upper()
            if ans == item["ans"]:
                print("✅ CORRECT! +100 Points!\n")
                score += 100
            else:
                print(f"❌ INCORRECT! Correct answer was {item['ans']}.\n")

        return f"Trivia Complete! Your Final Score: {score}/{len(questions)*100} points, {config.USER_NAME}!"
