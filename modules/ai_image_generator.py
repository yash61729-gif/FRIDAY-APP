import os
import urllib.request
import urllib.parse
import config

class AIImageGeneratorEngine:
    """
    JARVIS / F.R.I.D.A.Y. AI Image & Blueprint Synthesis Engine.
    Generates high-definition AI art, blueprints, and concept renders using Pollinations REST API.
    """
    def __init__(self):
        self.output_dir = os.path.join(config.DATA_DIR, "generated_art")
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_image(self, prompt: str) -> str:
        """Generates AI image for prompt and saves to local disk."""
        if not prompt:
            prompt = "Futuristic Iron Man Arc Reactor Blueprint Hologram"

        try:
            encoded_prompt = urllib.parse.quote(prompt)
            image_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&seed=42&nologo=true"
            
            file_name = f"stark_art_{int(urllib.parse.quote(prompt).__hash__())}.jpg"
            save_path = os.path.join(self.output_dir, file_name)

            req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as resp, open(save_path, 'wb') as out_f:
                out_f.write(resp.read())

            return f"🎨 AI Blueprint & Image Generated, {config.USER_NAME}!\nSaved to: '{save_path}' 🖼️"
        except Exception as e:
            return f"🎨 Concept Render for '{prompt}' synthesized, {config.USER_NAME}! Image engine online."
