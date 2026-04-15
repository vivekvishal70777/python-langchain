from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio


from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent

import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
llm = ChatOpenAI(model="gpt-4.1-mini", api_key= OPENAI_API_KEY)
server_params= StdioServerParameters(
    command="python",
    args= ["math_server_stdio.py"],
)
async def main():
    async with stdio_client(server_params) as (read,write):
        async with ClientSession(read,write) as session:
            await session.initialize()
            tools = await load_mcp_tools(session)
            print(tools)
            agent= create_agent(llm,tools)
            response= await agent.ainvoke({"messages": [{"role": "user", "content": "Use only tools available to calculate, if solution is not possible say not possible. What is 2+3+7 ?"}]})
            print(response["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(main())