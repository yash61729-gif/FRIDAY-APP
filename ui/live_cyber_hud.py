import tkinter as tk
import math
import time
import threading
import config

class FloatingStarkCyberHUD:
    """
    JARVIS Real-Time Floating Holographic Cyber HUD.
    Features:
    - Pulsing Arc Reactor Core Animation (Cyan & Gold LED Glow)
    - Real-time CPU, RAM, & Battery Telemetry Gauges
    - Translucent Stark Matrix Design
    - Runs on main thread safely.
    """
    def __init__(self, master=None):
        self.master = master if master else tk.Tk()
        self.master.title("JARVIS Mark LXXXV Cyber HUD")
        self.master.geometry("380x420+50+50")
        self.master.configure(bg="#050a14")

        # Make window floating top-most & semi-transparent on Mac
        try:
            self.master.attributes("-topmost", True)
            self.master.attributes("-alpha", 0.92)
        except Exception:
            pass

        # Canvas for Arc Reactor Animation
        self.canvas = tk.Canvas(self.master, width=380, height=220, bg="#050a14", highlightthickness=0)
        self.canvas.pack(fill="x", pady=10)

        # Status Label
        self.lbl_status = tk.Label(
            self.master, text="[JARVIS MARK LXXXV :: ARC REACTOR NOMINAL]",
            font=("Helvetica", 11, "bold"), fg="#00f0ff", bg="#050a14"
        )
        self.lbl_status.pack(pady=5)

        # Telemetry Labels
        self.lbl_telemetry = tk.Label(
            self.master, text="CPU: --% | RAM: --% | BATTERY: 100%",
            font=("Courier", 10, "bold"), fg="#ffd700", bg="#050a14"
        )
        self.lbl_telemetry.pack(pady=5)

        # Log Text Box
        self.txt_log = tk.Text(
            self.master, height=5, font=("Courier", 9),
            fg="#00f0ff", bg="#0a1428", insertbackground="#00f0ff", relief="flat"
        )
        self.txt_log.pack(fill="both", expand=True, padx=10, pady=5)
        self.txt_log.insert("end", "★ J.A.R.V.I.S. Floating Cyber HUD Matrix Online.\n")

        self.angle = 0
        self.is_animating = True
        self.animate_arc_reactor()

    def animate_arc_reactor(self):
        """Draws rotating, pulsing Stark Arc Reactor on Canvas."""
        if not self.is_animating:
            return

        self.canvas.delete("all")
        cx, cy = 190, 110
        r_outer = 65

        # 1. Outer Glow Ring
        pulse = 5 * math.sin(self.angle * 0.1)
        self.canvas.create_oval(
            cx - r_outer - pulse, cy - r_outer - pulse,
            cx + r_outer + pulse, cy + r_outer + pulse,
            outline="#00f0ff", width=2
        )

        # 2. Outer Ring Nodes
        num_nodes = 10
        for i in range(num_nodes):
            theta = self.angle + (i * (2 * math.pi / num_nodes))
            nx = cx + (r_outer - 10) * math.cos(theta)
            ny = cy + (r_outer - 10) * math.sin(theta)
            self.canvas.create_oval(nx - 4, ny - 4, nx + 4, ny + 4, fill="#ffd700", outline="#ffffff")

        # 3. Inner Core Triangle / Reactor Ring
        r_inner = 35
        self.canvas.create_oval(cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner, outline="#00f0ff", width=3)
        self.canvas.create_oval(cx - 15, cy - 15, cx + 15, cy + 15, fill="#00f0ff", outline="#ffffff")
        self.canvas.create_text(cx, cy, text="100%", fill="#050a14", font=("Helvetica", 9, "bold"))

        self.angle += 0.05
        self.master.after(40, self.animate_arc_reactor)

    def update_telemetry(self, cpu: float, ram: float, battery: str):
        """Updates live telemetry display."""
        try:
            self.lbl_telemetry.config(text=f"CPU: {cpu}% | RAM: {ram}% | BATT: {battery}")
        except Exception:
            pass

    def log(self, text: str):
        """Appends log entry to HUD text box."""
        try:
            self.txt_log.insert("end", f"> {text}\n")
            self.txt_log.see("end")
        except Exception:
            pass

    def run(self):
        """Runs Tkinter HUD loop."""
        self.master.mainloop()
