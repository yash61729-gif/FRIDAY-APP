import os
import sys
import subprocess
import webbrowser
import urllib.parse
import re
import requests
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
import config

class WebAutomationEngine:
    """
    JARVIS Real Automation Engine:
    - Worldwide Live Search & Browser Launcher (opens real browser & speaks live summaries)
    - World News Live Telecast (opens Google News / BBC News directly on screen & reads top headlines)
    - Auto Music & Video Player (finds top YouTube video and plays it automatically)
    - Popular Website Opener (YouTube, Spotify, Netflix, GitHub, ChatGPT, Google, Reddit, etc.)
    """
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

    def search_world_news(self) -> str:
        """
        Launches the Unified Single-Window Real-World Intelligence News Telecast Dashboard
        directly on your screen displaying all live news, articles, and graphs in ONE window!
        """
        print(f"\n[JARVIS Real World Search] Launching Unified Single-Window News Telecast Dashboard...")
        
        # Launch ui/real_news_dashboard.py in an isolated subprocess (satisfies macOS Cocoa main thread requirement)
        dashboard_script = os.path.join(config.BASE_DIR, "ui", "real_news_dashboard.py")
        if os.path.exists(dashboard_script):
            subprocess.Popen([sys.executable, dashboard_script])

        top_headline = "Global technological breakthroughs and international market benchmarks update."
        try:
            rss_url = "https://feeds.bbci.co.uk/news/world/rss.xml"
            res = requests.get(rss_url, headers=self.headers, timeout=3.0)
            if res.status_code == 200:
                root = ET.fromstring(res.content)
                first_item = root.find('.//item')
                if first_item is not None:
                    title_elem = first_item.find('title')
                    if title_elem is not None and title_elem.text:
                        top_headline = title_elem.text
        except Exception:
            pass

        return f"Opening Unified World News Intelligence Telecast on your screen, {config.USER_NAME}! Top breaking headline: '{top_headline}'."

    def play_music(self, query: str) -> str:
        """
        Master Auto-Player: Cleans media directive, extracts top YouTube video URL, and opens browser to play!
        """
        cleaned_query = re.sub(
            r"^(play music|play song|play video|play movie|play track|play stream|play|watch|stream|listen to|put on|open and play|show me)\s+",
            "", query, flags=re.IGNORECASE
        ).strip()

        if not cleaned_query:
            cleaned_query = "AC DC Highway to Hell"

        print(f"\n[JARVIS Auto-Player] Locating media stream for: '{cleaned_query}'...")
        encoded_query = urllib.parse.quote(cleaned_query)
        search_url = f"https://www.youtube.com/results?search_query={encoded_query}"

        try:
            res = requests.get(search_url, headers=self.headers, timeout=4.0)
            if res.status_code == 200:
                video_ids = re.findall(r"/watch\?v=([a-zA-Z0-9_-]{11})", res.text)
                if video_ids:
                    top_video_id = video_ids[0]
                    play_url = f"https://www.youtube.com/watch?v={top_video_id}"
                    webbrowser.open(play_url)
                    return f"Opening and playing '{cleaned_query.title()}' now, {config.USER_NAME}! 🎵▶️"
        except Exception as e:
            print(f"[Auto-Player Warning] {e}")

        webbrowser.open(search_url)
        return f"Opening '{cleaned_query.title()}' search stream, {config.USER_NAME}! 🎵▶️"

    def search_worldwide(self, query: str) -> str:
        """
        Executes worldwide web search, fetches summary text, speaks it, and opens browser tab!
        """
        cleaned_query = re.sub(r"^(search worldwide for|search for|search|find out|google)\s+", "", query, flags=re.IGNORECASE).strip()
        if not cleaned_query:
            cleaned_query = "Tony Stark Iron Man"

        print(f"\n[JARVIS Worldwide Search] Querying global network for: '{cleaned_query}'...")
        encoded_query = urllib.parse.quote(cleaned_query)
        google_url = f"https://www.google.com/search?q={encoded_query}"
        
        # Open in browser for full live experience
        webbrowser.open(google_url)

        try:
            wiki_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_query}"
            res = requests.get(wiki_url, headers=self.headers, timeout=3.0)
            if res.status_code == 200:
                data = res.json()
                extract = data.get("extract")
                if extract:
                    return f"Worldwide Search Result for '{cleaned_query}': {extract[:250]}..."
        except Exception:
            pass

        try:
            ddg_url = f"https://html.duckduckgo.com/html/?q={encoded_query}"
            res = requests.get(ddg_url, headers=self.headers, timeout=3.0)
            if res.status_code == 200:
                soup = BeautifulSoup(res.text, "html.parser")
                results = soup.find_all("a", class_="result__snippet")
                if results:
                    snippets = [r.get_text().strip() for r in results[:2]]
                    summary = " ".join(snippets)
                    return f"Worldwide Intelligence on '{cleaned_query}': {summary[:250]}..."
        except Exception:
            pass

        return f"Worldwide search completed for '{cleaned_query}'. Results loaded in your browser, {config.USER_NAME}."

    def open_popular_website(self, site_name: str) -> str:
        """
        Opens popular web services by short name (YouTube, Spotify, ChatGPT, GitHub, Netflix, Google, Reddit, etc.)
        """
        s = site_name.lower().strip()
        sites = {
            "youtube": "https://www.youtube.com",
            "spotify": "https://open.spotify.com",
            "chatgpt": "https://chatgpt.com",
            "github": "https://github.com",
            "netflix": "https://www.netflix.com",
            "google": "https://www.google.com",
            "reddit": "https://www.reddit.com",
            "amazon": "https://www.amazon.com",
            "twitter": "https://x.com",
            "x": "https://x.com",
            "wikipedia": "https://www.wikipedia.org",
            "stackoverflow": "https://stackoverflow.com"
        }

        for key, url in sites.items():
            if key in s:
                webbrowser.open(url)
                return f"Opening {key.title()} web interface, {config.USER_NAME}."

        if not s.startswith("http://") and not s.startswith("https://"):
            s = "https://" + s + ".com"
        webbrowser.open(s)
        return f"Opening web portal: {s}, {config.USER_NAME}."
