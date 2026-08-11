import webbrowser
import urllib.parse
import config

class AIArtGenerator:
    """
    JARVIS AI Art & Holographic Image Generator.
    Generates AI artwork dynamically based on user prompts.
    """
    def __init__(self):
        pass

    def generate_ai_art(self, prompt: str) -> str:
        """
        Launches AI Image synthesis engine for user prompt.
        """
        clean_prompt = prompt.replace("generate art", "").replace("draw", "").replace("create image", "").strip()
        if not clean_prompt:
            clean_prompt = "futuristic Iron Man suit in neon cyberpunk city 8k render"

        print(f"\n[JARVIS AI Vision Synthesizer] Rendering AI Artwork for: '{clean_prompt}'...")
        encoded = urllib.parse.quote(clean_prompt)
        art_url = f"https://pollinations.ai/p/{encoded}?width=1280&height=720&seed=42"

        webbrowser.open(art_url)
        return f"AI Artwork generated and rendered for prompt: '{clean_prompt}', {config.USER_NAME}! 🎨✨"
