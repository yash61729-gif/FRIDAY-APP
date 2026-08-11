import config

try:
    import psutil
    PSUTIL_AVAILABLE = True
except ImportError:
    PSUTIL_AVAILABLE = False

class BatteryGuardEngine:
    """
    JARVIS Arc Reactor Battery Guard & Power Telemetry Engine.
    Monitors Mac battery percentage, charging state, and remaining power runtime.
    """
    def __init__(self):
        pass

    def get_battery_status(self) -> str:
        """Returns battery percentage, plugged-in status, and power warnings."""
        if not PSUTIL_AVAILABLE:
            return f"psutil library required for Battery Telemetry, {config.USER_NAME}."

        try:
            battery = psutil.sensors_battery()
            if battery is None:
                return f"Battery sensors unavailable on this system, {config.USER_NAME}."

            percent = battery.percent
            plugged = battery.power_plugged
            plug_str = "Plugged in (Charging) 🔌" if plugged else "Discharging (Battery Power) 🔋"

            if percent <= 20 and not plugged:
                alert = "⚠️ ARC REACTOR POWER LOW! Plug in your charger soon!"
            elif percent >= 95 and plugged:
                alert = "⚡ Arc Reactor fully charged at 100%!"
            else:
                alert = "Power levels nominal."

            return (
                f"ARC REACTOR BATTERY TELEMETRY:\n"
                f"  - Level: {percent}%\n"
                f"  - Status: {plug_str}\n"
                f"  - System Note: {alert}"
            )
        except Exception as e:
            return f"Error reading battery sensors, {config.USER_NAME}: {e}"
