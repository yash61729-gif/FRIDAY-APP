import os
import sys
import tkinter as tk
from tkinter import ttk
import webbrowser
import math
import time

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from modules.world_telecast import WorldTelecastEngine

class RealisticWorldTelecastWindow:
    """
    Realistic Full-Screen Desktop World Intelligence & News Telecast HUD Window.
    Displays live real-world news articles, financial graphs, breaking headlines,
    and video telecast links directly on the user's desktop!
    """
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("J.A.R.V.I.S. Real-World Intelligence Telecast")
        self.root.geometry("1000x680+120+60")
        self.root.configure(bg="#05080e")
        self.root.attributes("-topmost", True)

        self.telecast_engine = WorldTelecastEngine()
        self.news_data = self.telecast_engine.get_live_world_news(limit=6)

        self.setup_ui()

    def setup_ui(self):
        # 1. Header Banner
        header_frame = tk.Frame(self.root, bg="#0b111e", height=60, highlightbackground="#00f0ff", highlightthickness=1)
        header_frame.pack(fill="x", side="top", padx=10, pady=10)

        title_lbl = tk.Label(
            header_frame,
            text="🔴 LIVE WORLD INTELLIGENCE TELECAST MATRIX",
            font=("Helvetica", 16, "bold"),
            fg="#00f0ff",
            bg="#0b111e"
        )
        title_lbl.pack(side="left", padx=20, pady=10)

        status_lbl = tk.Label(
            header_frame,
            text="STATUS: GLOBAL FEEDS ONLINE",
            font=("Helvetica", 11, "bold"),
            fg="#00ffcc",
            bg="#0b111e"
        )
        status_lbl.pack(side="right", padx=20, pady=10)

        # 2. Main Content Split View (Left: Articles & Live News, Right: Telemetry & Video Streams)
        main_container = tk.Frame(self.root, bg="#05080e")
        main_container.pack(fill="both", expand=True, padx=10, pady=5)

        # Left Column: News Articles
        left_col = tk.Frame(main_container, bg="#0a0f1d", highlightbackground="#00f0ff", highlightthickness=1)
        left_col.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        art_title = tk.Label(left_col, text="📰 REAL-TIME WORLD NEWS ARTICLES & BREAKING DISPATCHES", font=("Helvetica", 12, "bold"), fg="#ffd700", bg="#0a0f1d")
        art_title.pack(anchor="w", padx=15, pady=10)

        # News Cards Scrollable List
        canvas = tk.Canvas(left_col, bg="#0a0f1d", highlightthickness=0)
        scrollbar = ttk.Scrollbar(left_col, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#0a0f1d")

        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scrollbar.pack(side="right", fill="y")

        for idx, item in enumerate(self.news_data):
            card = tk.Frame(scrollable_frame, bg="#11192b", highlightbackground="#ffaa00" if idx==0 else "#1e2c45", highlightthickness=1)
            card.pack(fill="x", expand=True, padx=5, pady=6)

            badge = "🔴 BREAKING DISPATCH" if idx==0 else f"NEWS ITEM #{idx+1}"
            b_lbl = tk.Label(card, text=badge, font=("Helvetica", 9, "bold"), fg="#ff0055" if idx==0 else "#00f0ff", bg="#11192b")
            b_lbl.pack(anchor="w", padx=10, pady=(6,2))

            h_lbl = tk.Label(card, text=item["title"], font=("Helvetica", 11, "bold"), fg="#ffffff", bg="#11192b", wraplength=520, justify="left")
            h_lbl.pack(anchor="w", padx=10, pady=2)

            if item.get("summary"):
                s_lbl = tk.Label(card, text=item["summary"], font=("Helvetica", 9), fg="#aac0dd", bg="#11192b", wraplength=520, justify="left")
                s_lbl.pack(anchor="w", padx=10, pady=(0,6))

            if item.get("link"):
                btn = tk.Button(card, text="READ FULL ARTICLE ➔", font=("Helvetica", 9, "bold"), fg="#00f0ff", bg="#1b273d", activebackground="#00f0ff", activeforeground="#000", command=lambda l=item["link"]: webbrowser.open(l))
                btn.pack(anchor="e", padx=10, pady=(0,6))

        # Right Column: Live Graphs & Telecast Streams
        right_col = tk.Frame(main_container, bg="#0a0f1d", width=380, highlightbackground="#00f0ff", highlightthickness=1)
        right_col.pack(side="right", fill="y", padx=5, pady=5)

        g_title = tk.Label(right_col, text="📈 LIVE MARKET & NETWORK TELEMETRY", font=("Helvetica", 12, "bold"), fg="#ffd700", bg="#0a0f1d")
        g_title.pack(anchor="w", padx=15, pady=10)

        # Graph Canvas
        self.graph_canvas = tk.Canvas(right_col, bg="#05080e", width=350, height=140, highlightbackground="#00f0ff", highlightthickness=1)
        self.graph_canvas.pack(padx=15, pady=5)
        self.animate_graph()

        # Telecast Live Stream Buttons
        stream_lbl = tk.Label(right_col, text="📺 LIVE VIDEO NEWS TELECAST CHANNELS", font=("Helvetica", 11, "bold"), fg="#00f0ff", bg="#0a0f1d")
        stream_lbl.pack(anchor="w", padx=15, pady=(15,8))

        channels = [
            ("🔴 BBC World News Live", "https://www.youtube.com/results?search_query=bbc+news+live"),
            ("🔴 Reuters Live Telecast", "https://www.youtube.com/results?search_query=reuters+live"),
            ("🔴 Bloomberg Markets Live", "https://www.youtube.com/results?search_query=bloomberg+live"),
            ("🔴 TechCrunch AI Dispatches", "https://techcrunch.com/category/artificial-intelligence/")
        ]

        for name, link in channels:
            btn = tk.Button(
                right_col,
                text=name,
                font=("Helvetica", 10, "bold"),
                fg="#ffffff",
                bg="#1b273d",
                activebackground="#ffaa00",
                activeforeground="#000",
                command=lambda l=link: webbrowser.open(l)
            )
            btn.pack(fill="x", padx=15, pady=4)

        # Close Button
        close_btn = tk.Button(right_col, text="CLOSE TELECAST MATRIX", font=("Helvetica", 11, "bold"), fg="#ff3366", bg="#2a0f18", activebackground="#ff3366", activeforeground="#fff", command=self.root.destroy)
        close_btn.pack(side="bottom", fill="x", padx=15, pady=15)

    def animate_graph(self):
        """Draws animated sine-wave live telemetry graph on graph canvas."""
        self.graph_canvas.delete("all")
        width, height = 350, 140
        t = time.time() * 3

        points = []
        for x in range(0, width, 5):
            y = height / 2 + math.sin(x * 0.04 + t) * 30 + math.cos(x * 0.02 - t) * 15
            points.append((x, y))

        for i in range(len(points) - 1):
            x1, y1 = points[i]
            x2, y2 = points[i+1]
            self.graph_canvas.create_line(x1, y1, x2, y2, fill="#00f0ff", width=2)

        self.root.after(50, self.animate_graph)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = RealisticWorldTelecastWindow()
    app.run()
