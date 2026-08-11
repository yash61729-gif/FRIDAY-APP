import config

class AutonomousAgentEngine:
    """
    Stark Autonomous Goal Planner for J.A.R.V.I.S.
    Decomposes multi-step goals into actionable sub-tasks and executes them sequentially.
    """
    def __init__(self, jarvis_instance=None):
        self.jarvis = jarvis_instance

    def decompose_and_execute(self, complex_goal: str) -> list:
        """
        Decomposes complex user prompt into sub-commands.
        Example: "check system stats and search quantum computing and take screenshot"
        """
        results = []
        # Split directives on common conjunctions
        sub_tasks = [t.strip() for t in complex_goal.replace(" and ", ";").replace(" then ", ";").split(";") if t.strip()]

        print(f"\n[AUTONOMOUS PLANNER] Goal broken down into {len(sub_tasks)} sequential sub-routines:")
        for idx, task in enumerate(sub_tasks, 1):
            print(f"  --> Step {idx}: {task}")

        if not self.jarvis:
            return sub_tasks

        for idx, task in enumerate(sub_tasks, 1):
            print(f"\n[Executing Step {idx}/{len(sub_tasks)}]: '{task}'")
            try:
                self.jarvis.process_command(task)
                results.append(f"Step {idx} ('{task}'): Success")
            except Exception as e:
                results.append(f"Step {idx} ('{task}'): Failed ({e})")

        return results
