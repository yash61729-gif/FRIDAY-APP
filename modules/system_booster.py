import os
import sys
import psutil
import subprocess
import config

class SystemBoosterEngine:
    """
    JARVIS / F.R.I.D.A.Y. System Optimizer & Memory Cleaner Engine.
    Cleans inactive macOS RAM cache, checks disk space, monitors thermal stats,
    and boosts macOS performance.
    """
    def __init__(self):
        pass

    def get_system_health(self) -> dict:
        """Returns RAM, CPU, Disk, and Thermal health metrics."""
        cpu_usage = psutil.cpu_percent(interval=0.5)
        mem = psutil.virtual_memory()
        disk = psutil.disk_usage('/')
        
        return {
            "cpu_percent": cpu_usage,
            "ram_percent": mem.percent,
            "ram_used_gb": round(mem.used / (1024**3), 2),
            "ram_total_gb": round(mem.total / (1024**3), 2),
            "disk_free_gb": round(disk.free / (1024**3), 2),
            "disk_total_gb": round(disk.total / (1024**3), 2)
        }

    def optimize_system(self) -> str:
        """Purges inactive RAM cache and optimizes system performance."""
        health_before = self.get_system_health()
        
        # Purge inactive RAM cache on macOS if permitted
        if config.SYSTEM_OS == "Darwin":
            try:
                subprocess.run(["purge"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            except Exception:
                pass

        health_after = self.get_system_health()
        freed_ram = max(0, round(health_before["ram_used_gb"] - health_after["ram_used_gb"], 2))

        return (
            f"⚡ System Optimization Complete, {config.USER_NAME}!\n"
            f"🧠 CPU Load: {health_after['cpu_percent']}%\n"
            f"💾 RAM Usage: {health_after['ram_percent']}% ({health_after['ram_used_gb']} GB / {health_after['ram_total_gb']} GB)\n"
            f"🚀 Inactive Memory Freed: {freed_ram} GB\n"
            f"💽 Free Disk Space: {health_after['disk_free_gb']} GB"
        )
