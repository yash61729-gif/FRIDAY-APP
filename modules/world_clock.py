import datetime
import config

class WorldClockManager:
    """
    JARVIS Global World Clock & Timezone Converter.
    Reports real-time clock across world capitals.
    """
    def __init__(self):
        # UTC Offsets in hours
        self.offsets = {
            "london": 0,
            "paris": 1,
            "dubai": 4,
            "india": 5.5,
            "tokyo": 9,
            "sydney": 10,
            "new york": -5,
            "los angeles": -8,
            "chicago": -6
        }

    def get_world_time(self, city_query: str) -> str:
        """Calculates current time in requested global city."""
        c = city_query.lower().strip()
        now_utc = datetime.datetime.now(datetime.timezone.utc)

        for city, offset in self.offsets.items():
            if city in c:
                city_time = now_utc + datetime.timedelta(hours=offset)
                time_str = city_time.strftime("%I:%M %p (%A)")
                return f"Current time in {city.title()}: {time_str}, {config.USER_NAME}."

        # Default London / UTC
        london_time = now_utc.strftime("%I:%M %p (%A)")
        return f"Current time in London (UTC): {london_time}, {config.USER_NAME}."
