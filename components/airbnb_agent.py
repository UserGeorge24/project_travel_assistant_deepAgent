from typing import Any
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain.messages import HumanMessage
import asyncio
from get_model_instance import init_ollama_gpt_model
from langchain.agents.middleware import after_agent
from langchain.agents import AgentState
from langgraph.runtime import Runtime
from langchain.messages import ToolMessage, RemoveMessage

SERVER_NAME="airbnb"
AIRBNB_AGENT_NAME="airbnb_accomodation_agent"
AIRBNB_DESCRIPTION="Use it when you need to search for accomodations"
AIRBNB_SYSTEM_PROMPT=   """
                            You are an arirbnb guru. You task is search for an accomodations according to the user prompts. 
                        """

@after_agent
def trim_messages(state:AgentState, runtime:Runtime) -> dict[str, Any] | None:
    """Remove all the tool messages from the state"""
    messages=state["messages"]

    # Get all tool messages
    tool_messages=[ m for m in messages if isinstance(m, ToolMessage)]

    tobe_removed_messages={"messages": [RemoveMessage(id=m.id) for m in tool_messages]}

    # Remove every tool messages with an ID
    return tobe_removed_messages
    #return {"messages": [RemoveMessage(id=m.id) for m in tool_messages]}

async def get_airbnb_agent() -> Any:

    airbnb_client = MultiServerMCPClient(
                                            {
                                                SERVER_NAME: {
                                                    "command": "npx",
                                                    "args": [
                                                        "-y",
                                                        "@openbnb/mcp-server-airbnb",
                                                        "--ignore-robots-txt"
                                                    ],
                                                    "transport":"stdio"
                                                }
                                            }
                                        )

    airbnb_tools = await airbnb_client.get_tools(server_name=SERVER_NAME)

    airbnb_model= init_ollama_gpt_model()

    kiwi_agent = {
        "name": AIRBNB_AGENT_NAME,
        "description": AIRBNB_DESCRIPTION,
        "system_prompt": AIRBNB_SYSTEM_PROMPT,
        "tools": airbnb_tools,
        "model": airbnb_model
    }

    return kiwi_agent
