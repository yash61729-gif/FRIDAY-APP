import socket
import requests
import config

class NetworkIntelEngine:
    """
    Network Intelligence & Diagnostic Engine for J.A.R.V.I.S.
    Performs IP lookup, port scanning, WHOIS lookup, and connection diagnostics.
    """
    def __init__(self):
        pass

    def get_public_ip_and_location(self) -> str:
        """Fetches public IP address and geolocation information."""
        try:
            res = requests.get("https://ipapi.co/json/", timeout=5.0)
            if res.status_code == 200:
                d = res.json()
                return (
                    f"Network Intelligence Telemetry, {config.USER_NAME}:\n"
                    f"  - Public IP: {d.get('ip')}\n"
                    f"  - City: {d.get('city')}, {d.get('region')}\n"
                    f"  - Country: {d.get('country_name')}\n"
                    f"  - ISP: {d.get('org')}"
                )
        except Exception as e:
            print(f"[Network Intel Error] {e}")

        # Fallback local hostname IP
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            return f"Local Machine Hostname: {hostname} | Local IP: {local_ip}, {config.USER_NAME}."
        except Exception:
            return f"Network telemetry sensors offline."

    def scan_port(self, host: str = "localhost", port: int = 80) -> str:
        """Scans single host and port."""
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.5)
            result = s.connect_ex((host, port))
            s.close()
            status = "OPEN" if result == 0 else "CLOSED/FILTERED"
            return f"Port Scan Result for {host}:{port} -> Status: {status}, {config.USER_NAME}."
        except Exception as e:
            return f"Port scan error: {e}"
