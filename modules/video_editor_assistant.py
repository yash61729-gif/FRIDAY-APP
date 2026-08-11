import random
import config

class VideoEditorAssistantEngine:
    """
    AI Video Editing & Content Creation Suite tailored for Adarsh!
    Provides viral video hooks, editing pacing tips, color grading LUT ideas, and video script templates.
    """
    def __init__(self):
        self.hooks = [
            "🔥 'Stop building basic apps. Here is how I built a real Iron Man AI at 16...'",
            "⚡ 'This 1 AI trick will change how you code forever...'",
            "🤖 'I let my custom AI assistant control my MacBook for 24 hours...'",
            "🎥 '3 Editing secrets that make your tech reels look like a Hollywood film...'",
            "💡 'How I connected my iPad to my Mac to control my AI assistant remotely...'"
        ]

        self.editing_tips = [
            "✂️ **Pacing Tip**: Cut every 1.5 to 2.5 seconds on visual action beats to keep 85%+ retention!",
            "🎨 **Color Grading**: Use Teal & Orange contrast with strong shadows for that high-tech cinematic look.",
            "🎵 **Sound Design**: Add subtle futuristic swooshes (UI risers, bass drops, mechanical clicks) on text popups!",
            "📌 **Captions**: Use bold yellow/cyan auto-captions with 1 to 3 words per line for max mobile engagement."
        ]

    def get_reel_ideas(self) -> str:
        """Returns viral video hooks and editing ideas for Adarsh."""
        hook = random.choice(self.hooks)
        tip = random.choice(self.editing_tips)
        
        res = (
            f"🎬 **AI Video Editing Suite for {config.USER_NAME}** 🚀\n\n"
            f"🔥 **Viral Reel Hook Idea**:\n"
            f"  {hook}\n\n"
            f"💡 **Pro Video Editing Tip**:\n"
            f"  {tip}\n\n"
            f"🛠️ Recommended Apps: Premiere Pro, DaVinci Resolve, CapCut Pro."
        )
        return res
