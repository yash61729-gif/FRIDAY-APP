import random
import config

class VideoCreatorMasterSuite:
    """Category 2: AI Video Creator & Media Master (5 Features for Adarsh)."""
    
    def generate_short_script(self, topic: str = "AI & Coding") -> str:
        """Feature 6: Shorts / Reel Script Outline Generator."""
        return (
            f"🎬 **VIRAL SHORTS / REEL SCRIPT OUTLINE** 🍿\n"
            f"Topic: {topic}\n\n"
            f"⏱️ **0:00 - 0:03 (HOOK)**:\n"
            f"  'If you are still coding manually in 2026, you are doing it wrong...'\n\n"
            f"⚡ **0:03 - 0:15 (THE SECRET)**:\n"
            f"  Show screen record of custom F.R.I.D.A.Y. AI generating full Python code in 2 seconds.\n\n"
            f"🔥 **0:15 - 0:25 (THE RESULT)**:\n"
            f"  Show iPad remote control running live terminal commands.\n\n"
            f"📢 **0:25 - 0:30 (CALL TO ACTION)**:\n"
            f"  'Comment STARK and I'll send you the setup code!'"
        )

    def recommend_color_lut(self) -> str:
        """Feature 7: Cinematic Color Grading LUT Recommender."""
        luts = [
            "🎨 **Cyberpunk Neon**: High contrast, deep blacks, glowing cyan shadows, orange skin tones.",
            "🎬 **Blockbuster Sci-Fi**: Cool blue midtones, golden highlights, soft roll-off.",
            "Vintage Film 35mm**: Soft film grain, warm Kodak gold highlights, desaturated greens."
        ]
        return f"🎨 **CINEMATIC COLOR GRADING SUGGESTION** 🎥\n\n{random.choice(luts)}"

    def match_audio_sfx(self) -> str:
        """Feature 8: Cinematic Sound Effects & BGM Matcher."""
        return (
            f"🎵 **SOUND DESIGN & BGM RECOMMENDATION** 🎧\n\n"
            f"  ✦ Background Track: Synthwave / Cyberpunk Phonk (128 BPM)\n"
            f"  ✦ Transition SFX: Heavy Sci-Fi Riser + Mechanical Whoosh\n"
            f"  ✦ Text Popups: UI Digital Beep (High Frequency Pitch)\n"
            f"  ✦ Drop Beat: Low Bass Impact at 0:15 seconds!"
        )

    def generate_thumbnail_prompt(self, topic: str = "AI Assistant") -> str:
        """Feature 9: Viral YouTube Thumbnail Prompt Generator."""
        return (
            f"🖼️ **VIRAL YOUTUBE THUMBNAIL PROMPT** 📸\n\n"
            f"  ✦ Concept: 16-year-old creator next to glowing cyan Iron Man AI HUD orb.\n"
            f"  ✦ Text Overlay: 'I BUILT THIS AI AT 16!' (Bold Yellow, 3D Drop Shadow)\n"
            f"  ✦ Lighting: Neon Blue & Gold rim light, high contrast facial expression.\n"
            f"  ✦ Midjourney Prompt: `Cinematic 8k portrait of young tech creator holding glowing cyan arc reactor orb, sci-fi HUD graphics, octane render, 8k resolution --ar 16:9`"
        )

    def generate_video_seo(self, topic: str = "Iron Man AI") -> str:
        """Feature 10: YouTube Video Title & SEO Tag Generator."""
        return (
            f"📈 **YOUTUBE VIDEO TITLE & SEO TAGS** 🏷️\n\n"
            f"  ✦ Title 1: I Built a REAL Iron Man F.R.I.D.A.Y. AI at 16!\n"
            f"  ✦ Title 2: How I Control My MacBook with Voice & iPad (Custom AI)\n\n"
            f"  🏷️ **SEO Tags**:\n"
            f"  `#AI #Jarvis #Python #Coding #Tech #MacBook #IronMan #AIProject #Automation`"
        )
