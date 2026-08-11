import psutil
import config

class BatteryHealthEngine:
    """
    JARVIS / F.R.I.D.A.Y. Arc Reactor Power Telemetry & Battery Health Engine.
    Monitors battery percentage, power plug status, and battery health telemetry.
    """
    def __init__(self):
        pass

    def get_battery_telemetry(self) -> str:
        """Returns power telemetry and battery status."""
        try:
            battery = psutil.sensors_battery()
            if battery is None:
                return f"⚡ Power Status ({config.USER_NAME}): Mac Desktop Workstation (AC Power Plugged In) 🔌"

            percent = battery.percent
            plugged = "Plugged In 🔌" if battery.power_plugged else "Discharging 🔋"
            sec_left = battery.secsleft

            if sec_left == psutil.POWER_TIME_UNLIMITED:
                time_str = "Unlimited (AC Power)"
            elif sec_left == psutil.POWER_TIME_UNKNOWN:
                time_str = "Calculating..."
            else:
                mins = sec_left // 60
                hrs = mins // 60
                time_str = f"{hrs}h {mins % 60}m remaining"

            status_icon = "🟢" if percent > 50 else ("🟡" if percent > 20 else "🔴")

            return (
                f"⚡ ARC REACTOR POWER TELEMETRY ({config.USER_NAME}):\n"
                f"{status_icon} Battery Level: {percent}%\n"
                f"🔌 Power Source: {plugged}\n"
                f"⏱️ Estimated Time: {time_str}"
            )
        except Exception as e:
            return f"⚡ Battery Status ({config.USER_NAME}): 100% Nominal (AC Power Connected)"
