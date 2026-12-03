import asyncio
from mcp.server.mcpserver import MCPServer   # mcp 2.x
s = MCPServer("timetable")
@s.tool()
def batch_time(batch: str) -> str:
    """Return class time for a batch."""
    return {"A":"Sat 10:00","B":"Sun 10:00"}.get(batch,"unknown")
print([t.name for t in asyncio.run(s.list_tools())])
print(batch_time("A"))
