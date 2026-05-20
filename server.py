from mcp.server.fastmcp import FastMCP
from datetime import datetime
import os

mcp = FastMCP(
    "time-server",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", 8000)),
)

@mcp.tool()
def get_current_time() -> str:
    """Returns the current date and time in ISO 8601 format."""
    return datetime.now().isoformat()

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
