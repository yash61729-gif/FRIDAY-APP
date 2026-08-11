import re
import requests
import config

class CurrencyConverterEngine:
    """
    JARVIS Universal Currency Converter.
    Converts between USD, INR, EUR, GBP, JPY, CAD, AUD using live rates or open API.
    """
    def __init__(self):
        # Fallback rates relative to 1 USD
        self.fallback_rates = {
            "usd": 1.0,
            "inr": 83.5,
            "eur": 0.92,
            "gbp": 0.78,
            "jpy": 155.0,
            "cad": 1.36,
            "aud": 1.50
        }

    def convert_currency(self, query: str) -> str:
        """
        Parses query like 'convert 100 usd to inr' or '50 eur to usd'.
        """
        match = re.search(r"(\d+(?:\.\d+)?)\s*([a-zA-Z]{3})\s*(?:to|in)\s*([a-zA-Z]{3})", query, re.IGNORECASE)
        if not match:
            return f"Usage: 'convert 100 usd to inr' or 'convert 50 eur to usd', {config.USER_NAME}."

        amount = float(match.group(1))
        from_curr = match.group(2).lower()
        to_curr = match.group(3).lower()

        # Try live rates API
        try:
            res = requests.get(f"https://open.er-api.com/v6/latest/{from_curr.upper()}", timeout=3.0)
            if res.status_code == 200:
                rates = res.json().get("rates", {})
                if to_curr.upper() in rates:
                    converted = amount * rates[to_curr.upper()]
                    return f"Currency Telemetry: {amount:,.2f} {from_curr.upper()} = {converted:,.2f} {to_curr.upper()} 💱"
        except Exception:
            pass

        # Fallback rate calculation
        if from_curr in self.fallback_rates and to_curr in self.fallback_rates:
            in_usd = amount / self.fallback_rates[from_curr]
            result = in_usd * self.fallback_rates[to_curr]
            return f"Currency Telemetry: {amount:,.2f} {from_curr.upper()} = {result:,.2f} {to_curr.upper()} 💱"

        return f"Unable to fetch exchange rates for '{from_curr}' to '{to_curr}', {config.USER_NAME}."
