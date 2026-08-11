import re
import requests
from bs4 import BeautifulSoup
import config

class WebArticleSummarizerEngine:
    """
    JARVIS Web Page & Article Summarizer.
    Fetches web pages / news articles and generates concise executive summaries.
    100% free & open (Zero API key required).
    """
    def __init__(self):
        pass

    def summarize_article(self, url: str) -> str:
        """Fetches web page content from URL and returns a 3-bullet executive summary."""
        clean_url = url.strip()
        if not clean_url.startswith("http://") and not clean_url.startswith("https://"):
            clean_url = "https://" + clean_url

        print(f"\n[JARVIS Summarizer] Fetching article content from: {clean_url}...")

        headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }

        try:
            res = requests.get(clean_url, headers=headers, timeout=8)
            if res.status_code != 200:
                return f"Unable to fetch article from {clean_url} (HTTP {res.status_code}), {config.USER_NAME}."

            soup = BeautifulSoup(res.text, "html.parser")

            # Extract title
            title = soup.title.string.strip() if soup.title else "Web Article"

            # Extract paragraph text
            paragraphs = [p.get_text().strip() for p in soup.find_all("p") if len(p.get_text().strip()) > 40]
            full_text = " ".join(paragraphs)

            if not full_text:
                return f"No readable article body text found at {clean_url}, {config.USER_NAME}."

            # Split into clean sentences
            sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", full_text) if len(s.strip()) > 30]

            # Select top 3 representative sentences for executive summary
            top_bullets = sentences[:3] if len(sentences) >= 3 else sentences

            summary_output = (
                f"ARTICLE SUMMARY: '{title}' ({clean_url})\n" +
                "\n".join([f"  • {b}" for b in top_bullets]) +
                f"\n\nFull analysis complete, {config.USER_NAME}."
            )

            return summary_output

        except Exception as e:
            return f"Error summarizing web article at {clean_url}, {config.USER_NAME}: {e}"
