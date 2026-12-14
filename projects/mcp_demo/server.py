from mcp.server.mcpserver import MCPServer
mcp = MCPServer("sera-notes")
NOTES = {"quiz": "The quiz is Friday.", "boba": "The shop opens at 10."}

@mcp.tool()
def lookup(topic: str) -> str:
    """Return Sera's note about a topic."""
    return NOTES.get(topic, "no note")

if __name__ == "__main__":
    mcp.run()          # stdio transport
