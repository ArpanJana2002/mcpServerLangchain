import asyncio
import os
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq

load_dotenv()


async def main():
    # MCP client with multiple servers
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],
                "transport": "stdio",
            },
            "weather": {
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http",
            },
        }
    )

    # Make sure key is available
    assert os.getenv("GROQ_API_KEY"), "GROQ_API_KEY not set"

    # Fetch MCP tools
    tools = await client.get_tools()

    # Supported Groq model
    model = ChatGroq(
        model=os.getenv("GROQ_MODEL"),
        temperature=0,
    )

    # ReAct agent over MCP tools
    agent = create_react_agent(model, tools)

    math_response = await agent.ainvoke(
        {
            "messages": [
                ("user", "What is (10 + 20) * 3 / 2 - 5?")
            ]
        }
    )

    print("math_response:", math_response["messages"][-1].content)

    weather_response = await agent.ainvoke(
        {
            "messages": [
                ("user", "What is the weather in Mumbai?")
            ]
        }
    )
    print("weather_response:", weather_response["messages"][-1].content)




if __name__ == "__main__":
    asyncio.run(main())
