import asyncio
from mcp.server.mcpserver import MCPServer   # mcp 2.x
s=MCPServer("curriculum")
@s.tool()
def prerequisites(concept: str) -> list[str]:
    """List prerequisites."""
    return {"percentage":["ratio"]}.get(concept,[])
print(asyncio.run(s.list_tools())[0].name, prerequisites("percentage"))
