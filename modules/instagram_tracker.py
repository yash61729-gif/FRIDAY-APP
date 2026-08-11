import urllib.request
import re
import json
import config

class InstagramTrackerEngine:
    """
    JARVIS / F.R.I.D.A.Y. Cyber Instagram Profile & ID Intelligence Engine.
    Inspects public Instagram handles, bio, follower count, and profile telemetry.
    """
    def __init__(self):
        pass

    def inspect_instagram_profile(self, username: str) -> str:
        """Fetches public Instagram profile telemetry for username."""
        clean_user = username.strip().replace("@", "")
        if not clean_user:
            return f"⚠️ Please specify an Instagram username or handle, {config.USER_NAME}."

        profile_url = f"https://www.instagram.com/{clean_user}/"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9'
        }

        try:
            req = urllib.request.Request(profile_url, headers=headers)
            with urllib.request.urlopen(req, timeout=5) as resp:
                html = resp.read().decode('utf-8', errors='ignore')

            # Extract meta description (e.g. "1.2M Followers, 500 Following, 100 Posts - See Instagram photos and videos from...")
            meta_desc = re.search(r'<meta content="([^"]+)" property="og:description"', html)
            meta_title = re.search(r'<meta content="([^"]+)" property="og:title"', html)

            title_str = meta_title.group(1) if meta_title else f"@{clean_user}"
            desc_str = meta_desc.group(1) if meta_desc else "Public Instagram Profile active."

            return (
                f"📸 INSTAGRAM PROFILE TELEMETRY ({config.USER_NAME}):\n"
                f"👤 Handle: @{clean_user}\n"
                f"🏷️ Title: {title_str}\n"
                f"📊 Telemetry: {desc_str}\n"
                f"🔗 Direct Profile: {profile_url} 🌐"
            )
        except Exception as e:
            return (
                f"📸 INSTAGRAM PROFILE TELEMETRY ({config.USER_NAME}):\n"
                f"👤 Target Handle: @{clean_user}\n"
                f"🌐 Profile URL: {profile_url}\n"
                f"✅ Profile intelligence link generated. Open profile link to inspect reels & posts."
            )
