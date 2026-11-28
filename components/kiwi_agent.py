from langchain_mcp_adapters.client import MultiServerMCPClient
from typing import Any
from get_model_instance import init_ollama_gpt_model

# Constant
SERVER_NAME="kiwi_server"
KIWI_SYSTEM_PROMPT="""
            You are a helpful assistant. You task is get a plane tickets according to the user prompts.
            For searching use the 'search-flight' tool. 
    """
KIWI_DESCRIPTION="Use it when you need to get airplanes scheduling"
KIWI_AGENT_NAME="kiwi_airplane_agent"

async def get_kiwi_agent():

# TODO: Wheter run or not, do not start it again

    kiwi_client= MultiServerMCPClient(
                                        {
                                            SERVER_NAME: {
                                                            "transport": "streamable_http",
                                                            "url": "https://mcp.kiwi.com"
                                            }
                                        }
                                    )
# get tools
    kiwi_mcp_tools = await kiwi_client.get_tools(server_name=SERVER_NAME)

    kiwi_model=init_ollama_gpt_model()

    kiwi_agent = {
        "name": KIWI_AGENT_NAME,
        "description": KIWI_DESCRIPTION,
        "system_prompt": KIWI_SYSTEM_PROMPT,
        "tools": kiwi_mcp_tools,
        "model": kiwi_model,
    }

    return kiwi_agent