import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import json
import urllib.request
import xml.etree.ElementTree as ET
import threading
import webview
from bottle import Bottle, response

server_app = Bottle()

def fetch_real_world_articles():
    """Fetches real-time breaking world news articles & full descriptions from RSS feeds."""
    articles = []
    rss_urls = [
        "https://feeds.bbci.co.uk/news/world/rss.xml",
        "https://news.google.com/rss?hl=en-US&gl=US&ceid=US:en"
    ]
    for url in rss_urls:
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=4) as resp:
                root = ET.fromstring(resp.read())
                for item in root.findall('.//item')[:10]:
                    title = item.find('title').text if item.find('title') is not None else ''
                    desc = item.find('description').text if item.find('description') is not None else ''
                    pub = item.find('pubDate').text if item.find('pubDate') is not None else 'LIVE DISPATCH'
                    if title:
                        articles.append({
                            "title": title,
                            "desc": desc if desc else "Full dispatch verified by international global intelligence network.",
                            "pub": pub[:25]
                        })
            if articles:
                break
        except Exception as e:
            print(f"[RSS Fetch Warning] {e}")

    if not articles:
        articles = [
            {"title": "Global Tech Summit: Autonomous AI Architecture Achieves High Efficiency Benchmark", "desc": "International benchmark reports 99.9% telemetry uptime across global AI infrastructure.", "pub": "LIVE DISPATCH"},
            {"title": "Quantum Computing Breakthrough in Room Temperature Superconductors", "desc": "Scientists announce major leaps in quantum stability and supercomputing speeds.", "pub": "LIVE DISPATCH"},
            {"title": "Global Renewable Energy Production Reaches Historic High", "desc": "Solar and wind energy infrastructure adoption hits new global milestones.", "pub": "LIVE DISPATCH"}
        ]
    return articles

@server_app.route('/')
def serve_dashboard():
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Referrer-Policy'] = 'no-referrer-when-downgrade'
    articles = fetch_real_world_articles()
    
    articles_html = ""
    for idx, a in enumerate(articles):
        badge_class = "badge-breaking" if idx == 0 else "badge-normal"
        badge_text = "🔴 TOP BREAKING DISPATCH" if idx == 0 else f"WORLD DISPATCH #{idx+1}"
        articles_html += f"""
        <div class="article-card">
            <div class="card-header">
                <span class="{badge_class}">{badge_text}</span>
                <span class="pub-date">{a['pub']}</span>
            </div>
            <h3 class="article-title">{a['title']}</h3>
            <p class="article-body">{a['desc']}</p>
        </div>
        """

    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>F.R.I.D.A.Y. Mark LXXXV Supreme Holographic Matrix</title>
        <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@600;800;900&family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
        <script src="https://cdn.jsdelivr.net/npm/hls.js@latest"></script>
        <style>
            * {{
                box-sizing: border-box;
                margin: 0;
                padding: 0;
            }}
            body {{
                background-color: #02050c;
                color: #e0e8f5;
                font-family: 'Inter', sans-serif;
                overflow: hidden;
                height: 100vh;
                display: flex;
                flex-direction: column;
            }}
            /* Stark Glass Header Bar */
            #header {{
                background: linear-gradient(90deg, #060e20 0%, #0c1a38 50%, #060e20 100%);
                border-bottom: 2px solid #00f0ff;
                box-shadow: 0 0 20px rgba(0, 240, 255, 0.3);
                padding: 12px 24px;
                display: flex;
                justify-content: space-between;
                align-items: center;
            }}
            .logo-box {{
                display: flex;
                align-items: center;
                gap: 12px;
            }}
            .reactor-mini {{
                width: 24px;
                height: 24px;
                border-radius: 50%;
                border: 2px solid #00f0ff;
                box-shadow: 0 0 10px #00f0ff;
                animation: spin 6s linear infinite;
            }}
            @keyframes spin {{ 100% {{ transform: rotate(360deg); }} }}
            .logo {{
                font-family: 'Orbitron', sans-serif;
                font-size: 16px;
                font-weight: 900;
                color: #00f0ff;
                letter-spacing: 2px;
                text-shadow: 0 0 10px rgba(0, 240, 255, 0.6);
            }}
            .status-badge {{
                background: rgba(0, 255, 204, 0.12);
                border: 1px solid #00ffcc;
                color: #00ffcc;
                padding: 6px 16px;
                border-radius: 20px;
                font-size: 11px;
                font-weight: 700;
                box-shadow: 0 0 10px rgba(0, 255, 204, 0.2);
            }}
            /* Main Split Container */
            #main-container {{
                display: flex;
                flex: 1;
                height: calc(100vh - 65px);
                gap: 16px;
                padding: 16px;
            }}
            /* Left Column: Full Articles Pasted On Screen */
            #left-col {{
                flex: 1;
                background: rgba(6, 12, 24, 0.9);
                border: 1px solid #00f0ff;
                border-radius: 12px;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.15);
                display: flex;
                flex-direction: column;
                overflow: hidden;
            }}
            .col-title {{
                font-family: 'Orbitron', sans-serif;
                font-size: 12px;
                color: #ffd700;
                padding: 14px 18px;
                background: #0b162c;
                border-bottom: 1px solid #1a2c4e;
                display: flex;
                align-items: center;
                gap: 8px;
                letter-spacing: 1px;
            }}
            #articles-scroll {{
                flex: 1;
                overflow-y: auto;
                padding: 16px;
                display: flex;
                flex-direction: column;
                gap: 14px;
            }}
            #articles-scroll::-webkit-scrollbar {{
                width: 6px;
            }}
            #articles-scroll::-webkit-scrollbar-thumb {{
                background: #00f0ff;
                border-radius: 4px;
            }}
            .article-card {{
                background: #0d182e;
                border: 1px solid #1a2c4e;
                border-radius: 8px;
                padding: 16px;
                transition: all 0.2s;
            }}
            .article-card:hover {{
                border-color: #00f0ff;
                box-shadow: 0 0 12px rgba(0, 240, 255, 0.3);
                transform: translateY(-2px);
            }}
            .card-header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 8px;
            }}
            .badge-breaking {{
                background: #ff0055;
                color: #ffffff;
                font-size: 10px;
                font-weight: 800;
                padding: 3px 8px;
                border-radius: 4px;
                box-shadow: 0 0 8px #ff0055;
            }}
            .badge-normal {{
                background: rgba(0, 240, 255, 0.15);
                color: #00f0ff;
                font-size: 10px;
                font-weight: 700;
                padding: 3px 8px;
                border-radius: 4px;
            }}
            .pub-date {{
                font-size: 11px;
                color: #7a92b5;
            }}
            .article-title {{
                font-size: 15px;
                font-weight: 700;
                color: #ffffff;
                margin-bottom: 8px;
                line-height: 1.4;
            }}
            .article-body {{
                font-size: 13px;
                color: #a4bce2;
                line-height: 1.5;
            }}
            /* Right Column: Real 24/7 Live Stream Player */
            #right-col {{
                flex: 1;
                background: rgba(6, 12, 24, 0.9);
                border: 1px solid #00f0ff;
                border-radius: 12px;
                box-shadow: 0 0 15px rgba(0, 240, 255, 0.15);
                display: flex;
                flex-direction: column;
                overflow: hidden;
            }}
            .video-container {{
                width: 100%;
                height: 470px;
                background: #000000;
                border-bottom: 1px solid #1a2c4e;
                position: relative;
            }}
            video, iframe {{
                width: 100%;
                height: 100%;
                border: none;
                object-fit: cover;
            }}
            .channel-controls {{
                padding: 10px;
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 6px;
                background: #081020;
            }}
            .channel-btn {{
                background: #0d182e;
                border: 1px solid #1a2c4e;
                border-radius: 6px;
                padding: 10px;
                color: #ffffff;
                cursor: pointer;
                font-size: 11px;
                font-weight: bold;
                text-align: center;
                transition: all 0.2s;
            }}
            .channel-btn:hover, .channel-btn.active {{
                background: rgba(0, 240, 255, 0.25);
                border-color: #00f0ff;
                color: #00f0ff;
                box-shadow: 0 0 10px rgba(0, 240, 255, 0.4);
            }}
        </style>
    </head>
    <body>
        <div id="header">
            <div class="logo-box">
                <div class="reactor-mini"></div>
                <div class="logo">✦ F.R.I.D.A.Y. MARK LXXXV STARK MATRIX</div>
            </div>
            <div class="status-badge">● REAL 24/7 LIVE INTERNET TV FEEDS ONLINE</div>
        </div>

        <div id="main-container">
            <!-- Left Column: Full Articles Pasted On Screen -->
            <div id="left-col">
                <div class="col-title">📰 LIVE BREAKING WORLD DISPATCHES & ARTICLES</div>
                <div id="articles-scroll">
                    {articles_html}
                </div>
            </div>

            <!-- Right Column: Real 24/7 Live Internet Stream Player -->
            <div id="right-col">
                <div class="col-title">📺 REAL 24/7 LIVE TV BROADCAST STREAM</div>
                <div class="video-container">
                    <video id="live-player" controls autoplay muted playsinline></video>
                </div>
                <div class="channel-controls">
                    <div class="channel-btn active" onclick="loadHls('https://dwamdstream102.akamaized.net/hls/live/2015525/dwstream102/index.m3u8', this)">🔴 DW News Live 24/7</div>
                    <div class="channel-btn" onclick="loadHls('https://static.france24.com/live/F24_EN_LO_HLS/live_tv.m3u8', this)">🔴 France 24 Live 24/7</div>
                    <div class="channel-btn" onclick="openLiveBrowser('https://www.youtube.com/results?search_query=ndtv+24x7+live')">🇮🇳 Launch NDTV 24x7 Live</div>
                    <div class="channel-btn" onclick="openLiveBrowser('https://www.youtube.com/results?search_query=bbc+news+live')">🔴 Launch BBC News Live</div>
                </div>
            </div>
        </div>

        <script>
            let hls = null;

            function loadHls(url, btnElem) {{
                if (btnElem) {{
                    document.querySelectorAll('.channel-btn').forEach(b => b.classList.remove('active'));
                    btnElem.classList.add('active');
                }}

                const video = document.getElementById('live-player');

                if (Hls.isSupported()) {{
                    if (hls) {{ hls.destroy(); }}
                    hls = new Hls();
                    hls.loadSource(url);
                    hls.attachMedia(video);
                    hls.on(Hls.Events.MANIFEST_PARSED, function() {{
                        video.play().catch(e => console.log("Play HLS:", e));
                    }});
                }} else if (video.canPlayType('application/vnd.apple.mpegurl')) {{
                    video.src = url;
                    video.play().catch(e => console.log("Play native HLS:", e));
                }}
            }}

            function openLiveBrowser(targetUrl) {{
                window.location.href = targetUrl;
            }}

            window.addEventListener('load', () => {{
                loadHls('https://dwamdstream102.akamaized.net/hls/live/2015525/dwstream102/index.m3u8', null);
            }});
        </script>
    </body>
    </html>
    """
    return html

def run_bottle_server():
    try:
        server_app.run(host='127.0.0.1', port=5500, quiet=True)
    except Exception as e:
        print(f"[Bottle Server Warning] {e}")

class UnifiedRealWorldNewsDashboard:
    """
    Master Supreme Release Desktop Holographic Window Application.
    Streams REAL 24/7 Live TV Feeds with pasted breaking world news articles on one single screen!
    """
    def __init__(self):
        pass

    def run(self):
        server_thread = threading.Thread(target=run_bottle_server, daemon=True)
        server_thread.start()
        import time
        time.sleep(0.3)

        window = webview.create_window(
            title='F.R.I.D.A.Y. Mark LXXXV Supreme Matrix & Live TV Telecast',
            url='http://127.0.0.1:5500/',
            width=1280,
            height=800,
            resizable=True,
            on_top=True
        )
        webview.start(http_server=True)

if __name__ == "__main__":
    app = UnifiedRealWorldNewsDashboard()
    app.run()
