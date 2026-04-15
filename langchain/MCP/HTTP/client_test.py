from langchain_core.messages import HumanMessage
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

from langchain_mcp_adapters.tools import load_mcp_tools
from langchain.agents import create_agent
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model = "gpt-4.1-mini",api_key= OPENAI_API_KEY)
async def main():
    client= MultiServerMCPClient( {
        "math" :{
      #  "command" : "python",
       # "args" : ["math_server.py"],
        "url": "http://localhost:8089/mcp",
        "transport": "http",}}
    )
    tools = await client.get_tools()
    print(tools)
    agent = create_agent(llm, tools)
    math_response = await agent.ainvoke({"messages": [{"role": "user", "content": "Use only tools available to calculate, if solution is not possible say not possible. What is 2+3+7*10/65?"}]})
    print(math_response["messages"][-1].content)
if __name__ == "__main__":
    asyncio.run(main())