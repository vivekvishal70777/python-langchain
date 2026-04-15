from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio

from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent

server_params= StdioServerParameters(
    command= "python",
    args=["math_server.py"],
)
async def main():
    async with stdio_client(server_params) as (read,write):
        async with ClientSession(read,write) as session:

            await session.initialize()

            tools = await load_mcp_tools(session)
            print(tools)
if __name__ == "__main__":
    asyncio.run(main())