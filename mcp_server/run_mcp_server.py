import os
import sys

parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from mcp_server.mcp_brain import mcp
import config

def start_server():
    print("=" * 75)
    print(f"  ✦ J.A.R.V.I.S. FastMCP Decoupled Brain Server (Sagar Friday Stack) ✦")
    print(f"  Endpoint URL: {config.FASTMCP_SSE_URL}")
    print("=" * 75 + "\n")
    mcp.run(transport="sse", host=config.FASTMCP_HOST, port=config.FASTMCP_PORT)

if __name__ == "__main__":
    start_server()
