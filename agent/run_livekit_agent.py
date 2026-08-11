import os
import sys
import asyncio

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from agent.voice_agent import LiveKitVoicePipelineAgent

if __name__ == "__main__":
    agent = LiveKitVoicePipelineAgent()
    asyncio.run(agent.start_voice_session())
