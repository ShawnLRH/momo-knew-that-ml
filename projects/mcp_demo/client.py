import asyncio, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ALLOWED = {"lookup"}                      # the client-side permission list

async def main():
    params = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as s:
            await s.initialize()
            tools = await s.list_tools()                 # discovery
            print("tools:", [t.name for t in tools.tools])
            r = await s.call_tool("lookup", {"topic": "quiz"})   # real call
            print("lookup ->", r.content[0].text)
            try:                                          # error handling
                r = await s.call_tool("wipe", {})
                print("unknown tool ->", "error" if r.is_error else r.content)
            except Exception as e:
                print("unknown tool -> exception:", type(e).__name__)
            r = await s.call_tool("lookup", {"topic": 5})   # bad argument
            print("bad argument ->", "error" if r.is_error else r.content[0].text)

asyncio.run(main())
