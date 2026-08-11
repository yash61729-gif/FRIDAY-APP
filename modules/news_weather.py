import requests
from bs4 import BeautifulSoup
import config

class NewsWeatherManager:
    """
    Fetches real-time weather reports and news headlines without paid API keys.
    Uses free Open-Meteo & wttr.in weather APIs and RSS news channels.
    """
    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
        }

    def get_weather(self, city: str = "London") -> str:
        """
        Fetches current weather telemetry from wttr.in / open-meteo (100% free, zero API key).
        """
        try:
            url = f"https://wttr.in/{city}?format=j1"
            res = requests.get(url, headers=self.headers, timeout=4.0)
            if res.status_code == 200:
                data = res.json()
                current = data["current_condition"][0]
                temp_c = current["temp_C"]
                temp_f = current["temp_F"]
                desc = current["weatherDesc"][0]["value"]
                humidity = current["humidity"]
                wind = current["windspeedKmph"]

                return (
                    f"Weather Report for {city.title()}, {config.USER_NAME}: "
                    f"{desc}, Temperature: {temp_c}°C ({temp_f}°F), "
                    f"Humidity: {humidity}%, Wind Speed: {wind} km/h."
                )
        except Exception as e:
            print(f"[Weather Feed Info] wttr fallback trigger: {e}")

        # Fallback simple text weather
        try:
            res_text = requests.get(f"https://wttr.in/{city}?format=3", headers=self.headers, timeout=3.0)
            if res_text.status_code == 200:
                return f"Weather status for {city.title()}: {res_text.text.strip()}"
        except Exception:
            pass

        return f"Weather satellite signal unavailable for '{city}', {config.USER_NAME}."

    def get_news_headlines(self, count: int = 5) -> str:
        """
        Parses top headlines from free BBC World RSS feed.
        """
        try:
            rss_url = "http://feeds.bbci.co.uk/news/rss.xml"
            res = requests.get(rss_url, headers=self.headers, timeout=5.0)
            if res.status_code == 200:
                soup = BeautifulSoup(res.content, "xml")
                items = soup.find_all("item")
                headlines = []
                for idx, item in enumerate(items[:count], 1):
                    title = item.title.text.strip()
                    headlines.append(f"{idx}. {title}")
                
                news_summary = "\n".join(headlines)
                return f"Top World News Headlines, {config.USER_NAME}:\n{news_summary}"
        except Exception as e:
            print(f"[News Feed Error] {e}")

        return f"News telecommunication feeds currently offline, {config.USER_NAME}."
