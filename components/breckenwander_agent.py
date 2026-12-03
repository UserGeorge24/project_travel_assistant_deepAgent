from mcp.server.fastmcp import FastMCP
from langchain.tools import tool
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
from get_model_instance import init_ollama_gpt_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from printer import print_out, print_agent_result
from select_tools import select_tools

BRECKENWANDER_AGENT_NAME="breckenwander_agent"
BRECKENWANDER_DESCRIPTION="Use it when you need to search for experiences, tours, and activities"
BRECKENWANDER_SYSTEM_PROMPT=  """
                        You are a travel experiences assistant.

                        Your responsibility is to search for:
                        - Tours and guided experiences
                        - Outdoor activities
                        - Hiking and adventure experiences
                        - Sightseeing activities
                        - Local attractions and things to do

                        Use Peek MCP tools whenever the user requests bookable
                        experiences or activities.

                        Use the actual search criteria provided by the user.
                        Do not invent prices, availability, or experiences.

                        If Peek does not return relevant results, explain that
                        clearly instead of fabricating recommendations.
                    """

async def get_breckenwander_tools():
    breckenwander_client= MultiServerMCPClient(
                                        {
                                            "breckenwander": {
                                                "transport": "streamable-http",
                                                "url": "https://mcp.breckenwander.com/mcp"
                                            }
                                        }
                                    )

    tools = await breckenwander_client.get_tools( )

    # Only allow the search_experiencies
    # The other tools are covered my another agents
    #      'search_flights', 'search_hotels', 'build_trip'
    tools = select_tools( tools = tools,
                            include = [
                                        'search_experiences',
                                    ]
                                )

    return tools

async def get_breckenwander_agent(prompt:str):

    breckenwander_mcp_tools= await get_breckenwander_tools()

    breckenwander_model=init_ollama_gpt_model()

    breckenwander_agent = {
        "name":BRECKENWANDER_AGENT_NAME,
        "description":BRECKENWANDER_DESCRIPTION,
        "system_prompt":BRECKENWANDER_SYSTEM_PROMPT,
        "tools": breckenwander_mcp_tools,
        "model": breckenwander_model,
    }

    return breckenwander_agent

#    agent= create_agent(
#                        name=BRECKENWANDER_AGENT_NAME,
#                        system_prompt=BRECKENWANDER_SYSTEM_PROMPT,
#                        tools=breckenwander_mcp_tools,
#                        model=breckenwander_model
#                    )

#    return await agent.ainvoke(
#                        {"messages":[HumanMessage(content=prompt)]},
#                        {"configurable":{"thread_id":"1"}},
#                    )

if __name__ == "__main__":

    breckenwander_agent=asyncio.run(get_breckenwander_agent("What food tours can I book in Rome in 2026 December?"))

    print_agent_result(breckenwander_agent)