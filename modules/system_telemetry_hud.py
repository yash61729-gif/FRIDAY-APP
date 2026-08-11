import psutil
import config

class SystemTelemetryHUDEngine:
    """
    JARVIS / F.R.I.D.A.Y. Live Hardware & Telemetry Engine.
    Reports real-time CPU core usage, memory stats, disk usage, and process count.
    """
    def __init__(self):
        pass

    def get_hardware_telemetry(self) -> str:
        """Returns hardware telemetry overview."""
        cpu_pct = psutil.cpu_percent(interval=0.5)
        cpu_cores = psutil.cpu_count(logical=True)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        proc_count = len(psutil.pids())

        mem_used_gb = mem.used / (1024**3)
        mem_total_gb = mem.total / (1024**3)
        disk_free_gb = disk.free / (1024**3)

        return (
            f"🖥️ STARK HARDWARE TELEMETRY ({config.USER_NAME}):\n"
            f"⚡ CPU Utilization: {cpu_pct}% across {cpu_cores} Cores\n"
            f"🧠 RAM Memory: {mem_used_gb:.1f} GB / {mem_total_gb:.1f} GB ({mem.percent}% used)\n"
            f"💾 SSD Storage: {disk_free_gb:.1f} GB Free ({disk.percent}% used)\n"
            f"📊 Active System Tasks: {proc_count} processes"
        )
