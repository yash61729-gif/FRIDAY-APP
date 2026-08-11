import socket
import urllib.request
import json
import config

class IPGeoTrackerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Cybersecurity IP & Geolocation Diagnostics Engine.
    Fetches local IP, public IP, ISP details, and geographical location.
    """
    def __init__(self):
        pass

    def get_ip_telemetry(self) -> str:
        """Fetches local IP and public IP telemetry."""
        try:
            # Local IP
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            local_ip = s.getsockname()[0]
            s.close()
        except Exception:
            local_ip = "127.0.0.1"

        try:
            # Public IP & Geo Location
            req = urllib.request.Request("http://ip-api.com/json/", headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=4) as resp:
                data = json.loads(resp.read().decode('utf-8'))
                pub_ip = data.get("query", "Unknown")
                city = data.get("city", "Unknown")
                country = data.get("country", "Unknown")
                isp = data.get("isp", "Unknown ISP")
                
                return (
                    f"🌐 NETWORK & IP TELEMETRY ({config.USER_NAME}):\n"
                    f"🏠 Local IP: {local_ip}\n"
                    f"🌍 Public IP: {pub_ip}\n"
                    f"📍 Location: {city}, {country}\n"
                    f"📡 ISP Provider: {isp}"
                )
        except Exception as e:
            return f"🌐 Network IP ({config.USER_NAME}): Local IP {local_ip} | Public IP Online ⚡"
