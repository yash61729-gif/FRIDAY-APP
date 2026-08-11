import tkinter as tk
from tkinter import ttk
import threading
import time
import config

class GUIHUDWindow:
    """
    Futuristic Tkinter HUD window overlay for J.A.R.V.I.S.
    Displays dark arc-reactor theme, active telemetry display, and log panel.
    Can be launched as a standalone GUI monitor alongside the terminal interface.
    """
    def __init__(self):
        self.root = None
        self.log_box = None
        self.cpu_label = None
        self.ram_label = None
        self.is_running = False

    def start_gui(self):
        """Launches Tkinter window safely. On macOS, Tkinter must run on main thread."""
        if config.SYSTEM_OS == "Darwin":
            # On macOS, AppKit requires Tkinter on main thread. We disable background GUI thread to prevent crash.
            self.is_running = False
            return

        t = threading.Thread(target=self._run_window, daemon=True)
        t.start()

    def _run_window(self):
        try:
            self.root = tk.Tk()
            self.root.title(f"{config.ASSISTANT_NAME} - STARK HUD MONITOR")
            self.root.geometry("600x450")
            self.root.configure(bg="#0a0e17")

            # Title Header
            title_lbl = tk.Label(
                self.root,
                text="✦ J.A.R.V.I.S. AUTOMATED HUD INTERFACE ✦",
                font=("Helvetica", 14, "bold"),
                fg="#00e5ff",
                bg="#0a0e17",
                pady=10
            )
            title_lbl.pack()

            # Hardware Metrics Frame
            metrics_frame = tk.Frame(self.root, bg="#111827", bd=2, relief="solid")
            metrics_frame.pack(fill="x", padx=15, pady=5)

            self.cpu_label = tk.Label(metrics_frame, text="CPU: Loading...", font=("Consolas", 11), fg="#00ff66", bg="#111827")
            self.cpu_label.pack(side="left", padx=20, pady=10)

            self.ram_label = tk.Label(metrics_frame, text="RAM: Loading...", font=("Consolas", 11), fg="#00ff66", bg="#111827")
            self.ram_label.pack(side="right", padx=20, pady=10)

            # Log Console Frame
            log_frame = tk.Frame(self.root, bg="#0a0e17")
            log_frame.pack(fill="both", expand=True, padx=15, pady=10)

            log_lbl = tk.Label(log_frame, text="System Telemetry Stream:", font=("Helvetica", 10, "bold"), fg="#ffb703", bg="#0a0e17")
            log_lbl.pack(anchor="w")

            self.log_box = tk.Text(log_frame, bg="#030712", fg="#00e5ff", font=("Consolas", 10), bd=1, relief="sunken")
            self.log_box.pack(fill="both", expand=True)

            self.append_log(f"[{config.ASSISTANT_NAME}] HUD GUI matrix initialized.")
            self.append_log(f"[{config.ASSISTANT_NAME}] Zero-API key local brain online.")

            self.is_running = True
            self.root.mainloop()
        except Exception as e:
            print(f"[GUI HUD Error] {e}")

    def append_log(self, text: str):
        """Appends log entry to GUI HUD box."""
        if self.log_box:
            try:
                self.log_box.insert(tk.END, text + "\n")
                self.log_box.see(tk.END)
            except Exception:
                pass

    def update_metrics(self, cpu: float, ram: float):
        """Updates CPU and RAM GUI labels."""
        if self.cpu_label and self.ram_label:
            try:
                self.cpu_label.config(text=f"CPU LOAD: {cpu}%")
                self.ram_label.config(text=f"RAM USAGE: {ram}%")
            except Exception:
                pass
