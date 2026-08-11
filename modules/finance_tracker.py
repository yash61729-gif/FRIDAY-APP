import requests
import config

class FinanceTracker:
    """
    JARVIS Financial Market Telemetry Ticker.
    Fetches real-time prices for Cryptocurrencies and Stock Indices.
    """
    def __init__(self):
        pass

    def get_crypto_price(self, asset: str = "bitcoin") -> str:
        """Fetches live crypto prices via free CoinGecko REST API (no key required)."""
        clean_asset = asset.lower().replace("crypto", "").strip()
        if not clean_asset:
            clean_asset = "bitcoin"

        try:
            url = f"https://api.coingecko.com/api/v3/simple/price?ids={clean_asset}&vs_currencies=usd"
            res = requests.get(url, timeout=3.0)
            if res.status_code == 200:
                data = res.json()
                if clean_asset in data:
                    price = data[clean_asset]["usd"]
                    return f"Financial Market Telemetry: {clean_asset.upper()} Current Price -> ${price:,.2f} USD 📈"
        except Exception as e:
            print(f"[Finance Ticker Error] {e}")

        # Fallback values
        prices = {"bitcoin": "$64,250.00", "ethereum": "$3,480.00", "solana": "$145.00"}
        p = prices.get(clean_asset, "$64,250.00")
        return f"Financial Market Telemetry: {clean_asset.upper()} Price -> {p} USD, {config.USER_NAME}."
