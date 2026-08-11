import os
import sys

# Add parent directory to sys.path so modules can be imported
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import config
from fastmcp import FastMCP

from modules.web_automation import WebAutomationEngine
from modules.news_weather import NewsWeatherManager
from modules.system_control import SystemController
from modules.whatsapp_automation import WhatsAppAutomationEngine
from modules.call_automation import CallAutomationEngine
from modules.mode_switcher import SystemModeSwitcherEngine
from modules.memory_recall import MemoryRecallEngine
from modules.web_summarizer import WebArticleSummarizerEngine
from modules.code_debugger import CodeDebuggerEngine

# Initialize FastMCP Server (Sagar Friday/Ultron Stack)
mcp = FastMCP(
    name=config.FASTMCP_SERVER_NAME,
    instructions="J.A.R.V.I.S. FastMCP Decoupled Brain Server (SSE & STDIO Protocol)"
)

# Engine Singletons
web_engine = WebAutomationEngine()
news_engine = NewsWeatherManager()
sys_engine = SystemController()
whatsapp_engine = WhatsAppAutomationEngine()
call_engine = CallAutomationEngine(whatsapp_engine=whatsapp_engine)
mode_engine = SystemModeSwitcherEngine()
memory_engine = MemoryRecallEngine()
summarizer_engine = WebArticleSummarizerEngine()
debugger_engine = CodeDebuggerEngine()

@mcp.tool()
def search_web(query: str) -> str:
    """Executes worldwide DuckDuckGo web search."""
    return web_engine.search_duckduckgo(query)

@mcp.tool()
def get_news() -> str:
    """Fetches top global news headlines."""
    return news_engine.get_news_headlines()

@mcp.tool()
def get_system_telemetry() -> str:
    """Returns CPU load, RAM usage, and battery level telemetry."""
    stats = sys_engine.get_system_stats()
    return f"CPU: {stats['cpu']}%, RAM: {stats['ram_percent']}%, Battery: {stats['battery']}"

@mcp.tool()
def send_whatsapp(target: str, message: str) -> str:
    """Sends native macOS WhatsApp message to contact or phone number."""
    return whatsapp_engine.send_whatsapp_message(target, message)

@mcp.tool()
def make_voice_call(target: str) -> str:
    """Initiates automated WhatsApp Voice Call on macOS."""
    return call_engine.make_call(target)

@mcp.tool()
def switch_mode(mode_name: str) -> str:
    """Switches system work mode (developer mode, entertainment mode, focus mode, security mode)."""
    return mode_engine.set_mode(mode_name)

@mcp.tool()
def store_memory(fact: str) -> str:
    """Stores a fact or preference in permanent memory vault."""
    return memory_engine.remember_fact(fact)

@mcp.tool()
def recall_memories() -> str:
    """Recalls all facts stored in personal memory vault."""
    return memory_engine.recall_memories()

@mcp.tool()
def summarize_article(url: str) -> str:
    """Fetches web page and generates executive bullet summary."""
    return summarizer_engine.summarize_article(url)

@mcp.tool()
def audit_code(file_or_code: str) -> str:
    """Runs Python AST code audit for syntax errors."""
    if file_or_code.endswith(".py") or "/" in file_or_code:
        return debugger_engine.debug_file(file_or_code)
    return debugger_engine.debug_snippet(file_or_code)

if __name__ == "__main__":
    print(f"[FastMCP Brain] Starting {config.FASTMCP_SERVER_NAME} on {config.FASTMCP_HOST}:{config.FASTMCP_PORT}...")
    mcp.run(transport="sse", host=config.FASTMCP_HOST, port=config.FASTMCP_PORT)
