from deepagents import create_deep_agent
from langchain.messages import HumanMessage
from get_model_instance import init_ollama_gpt_model
from kiwi_agent import get_kiwi_agent
from airbnb_agent import get_airbnb_agent, trim_messages
from breckenwander_agent import get_breckenwander_agent
from orchestra_agent import ORCHESTRA_AGENT_SYSTEM_PROMPT
from printer import print_agent_result
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import ModelFallbackMiddleware, ModelCallLimitMiddleware, PIIMiddleware
from typing import Any
from deepagents.backends import (
                                CompositeBackend,
                                StateBackend,
                                FilesystemBackend )
from pathlib import Path
import random
import asyncio
from pprint import pprint 
import re

async def get_sub_agents():

# 1. Build kiwi agent
    kiwi_agent = await get_kiwi_agent()

# 2. Build airbnb agent
    airbnb_agent = await get_airbnb_agent()

# 3. Get Breckenwander agent
    breckenwander_agent = await get_breckenwander_agent()

    subagents = [kiwi_agent, airbnb_agent, breckenwander_agent]
    return subagents

async def get_main_agent(user_id:int):

    subagents= await get_sub_agents()

    model_ollama = init_ollama_gpt_model()

    user_dir = Path("D:\\python\\project_travel_assistant_deepAgent\\memories") / str(user_id)

    if not user_dir.exists():
        user_dir.mkdir(exist_ok=False)

    backend = CompositeBackend(
        # Default is used for any path are not macthed with the routes
        # So the not matched pathed will be stored in memory  
        default=StateBackend(),

        # It scopes what the agent can touch on your machine.
        # The /memories/ is a virtal path. If the modell write it than the phisical root_dir is written as well
        # How does it write: An edit_file on /memories/preferences.md is routed through the CompositeBackend to the FilesystemBackend, 
        # and the updated content is written on disk under project_travel_assistant_deepAgent/memories/{user_id}
        routes={
                "/memories/": FilesystemBackend(
                                                root_dir=str(user_dir),
                                                virtual_mode=True,
                                                )
                },
        )

# Notes:
#       - summarizationMiddleware() is run as native for deepagents
    agent_orchestra = create_deep_agent(
        model           = model_ollama,
        subagents       = subagents,
        system_prompt   = ORCHESTRA_AGENT_SYSTEM_PROMPT,
        checkpointer    = InMemorySaver(), # Used for short term in memory, memory management 
        memory          = ["/memories/preferences.md"], # Tells the agent which files are its memory in virtual level
        backend         = backend,
        middleware      = [ #trim_messages,
                        # If the main model was failed than than a fallback can be used
                        # It can be used if the main model reached a call limit below
                        # TODO => ModelFallbackMiddleware(""),
                        # The middleware tracks the number of model calls made during a single run (invocation) of the agent 
                            ModelCallLimitMiddleware(run_limit=10,
                                                     exit_behavior="end" ),
                        # Lets hide the personal data, it works only for cerdit card for the input and use the built in mechanism
                        # So the card data wont be sent to the model, it will be redacted and the model will see only a [REDACTED_CREDIT_CARD] text
                            PIIMiddleware("credit_card",
                                          apply_to_input=True,
                                          strategy="redact")]
    )

    return agent_orchestra

async def main(tobe_send:Any, user_id:int):

    agent_orchestra = await get_main_agent(user_id)
    
    #result = await agent_orchestra.ainvoke(
    #            tobe_send,
    #            stream_mode="messages", 
    #            config= {"configurable":{"thread_id":"1"}}, 
    #           version="v2"           
    #)

    
    async for chunk in agent_orchestra.astream(
        tobe_send,
        stream_mode=["values"],
        config= {"configurable":{"thread_id":"1"}}, 
        version="v2"           
    ):
        pprint(chunk)

    #return result

if __name__ == '__main__':

    """
        " I want to travel from Budapest to Rome at 2027. " \
        " From date is 17 of may, the to date is 24 of May. " \
        " Searh for an airplane schedules, I prefer the second class." \
        " I need an airbnb accomodation as well, i prefer the accesiblity with wheelchair and"
        " the self check-in and the waterfront houses." \
        " I will travel alone and Im looking for in range 100-500 EUR / night." \
        " I need some todos, tours, and activities in Rome at above range. "    
    """
        
    prompt={ "messages":[   
                        HumanMessage(   
                                        " I want to travel from Budapest to Rome at 2027. " \
                                        " From date is 17 of may, the to date is 24 of May. " \
                                        " Searh for an airplane schedules, I prefer the second class." \
                                        " I need an airbnb accomodation as well, i prefer the accesiblity with wheelchair and"
                                        " the self check-in and the waterfront houses." \
                                        " I will travel alone and Im looking for in range 100-500 EUR / night." \
                                        " I need some todos, tours, and activities in Rome at above dates. "
                                    )
                        ]}

    result=asyncio.run(main(   tobe_send=prompt,
                        # random.randrange(1,100)
                        user_id=19))

    #print_agent_result(result)