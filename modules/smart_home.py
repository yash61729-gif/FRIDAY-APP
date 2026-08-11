import config

class SmartHomeSimulator:
    """
    Stark Arc Reactor & Smart Environment Simulator for J.A.R.V.I.S.
    Controls ambient lighting themes, thermostat temperatures, and arc reactor output simulation.
    """
    def __init__(self):
        self.state = {
            "arc_reactor_output": "100% (Nominal)",
            "ambient_light": "Arc Blue (100% Brightness)",
            "workshop_temp": "21.5°C",
            "security_perimeter": "Active"
        }

    def set_ambient_lighting(self, theme: str) -> str:
        """Sets lighting color preset (Stark Gold, Arc Blue, Stealth Dark, Emergency Red)."""
        t = theme.lower().strip()
        if "gold" in t:
            self.state["ambient_light"] = "Stark Gold (85% Brightness)"
        elif "blue" in t or "arc" in t:
            self.state["ambient_light"] = "Arc Reactor Blue (100% Brightness)"
        elif "stealth" in t or "dark" in t:
            self.state["ambient_light"] = "Stealth Black (15% Dimmed)"
        elif "red" in t or "alert" in t:
            self.state["ambient_light"] = "Emergency Red Alert"
        else:
            self.state["ambient_light"] = theme.title()

        return f"Ambient workshop lighting adjusted to: '{self.state['ambient_light']}', {config.USER_NAME}."

    def get_arc_reactor_status(self) -> str:
        """Reports Arc Power Matrix status."""
        return (
            f"STARK ARC REACTOR MATRIX STATUS:\n"
            f"  - Power Core Output: {self.state['arc_reactor_output']}\n"
            f"  - Ambient Workshop Lighting: {self.state['ambient_light']}\n"
            f"  - Thermostat Target: {self.state['workshop_temp']}\n"
            f"  - Perimeter Defense: {self.state['security_perimeter']}."
        )
