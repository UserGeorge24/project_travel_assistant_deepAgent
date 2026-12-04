from langchain.messages import ToolMessage, AIMessageChunk
from typing import Any

import json
from pprint import pprint

from langchain_core.messages import (
    BaseMessage,
    AIMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
    FunctionMessage,
    ChatMessage,
)


def json_serializer(obj):
    """Handle objects that are not JSON serializable."""
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    if hasattr(obj, "dict"):
        return obj.dict()
    return str(obj)


def print_agent_result(result: dict):
    """
    Display a LangChain agent result in a structured format.
    """

    print("\n" + "=" * 80)
    print("LANGCHAIN AGENT EXECUTION RESULT")
    print("=" * 80)

    # Handle dictionary results (LangChain / LangGraph)
    if isinstance(result, dict):
        messages = result.get("messages", [])

    # Handle list results
    elif isinstance(result, list):
        messages = result

    #messages = result.get("messages", [])

    print(f"\nTotal messages: {len(messages)}")

    for index, message in enumerate(messages, start=1):

        print("\n" + "-" * 80)
        print(f"MESSAGE #{index}")
        print("-" * 80)

        if isinstance(message, AIMessage):
            message_type = "AIMessage"

        elif isinstance(message, HumanMessage):
            message_type = "HumanMessage"

        elif isinstance(message, SystemMessage):
            message_type = "SystemMessage"

        elif isinstance(message, ToolMessage):
            message_type = "ToolMessage"

        elif isinstance(message, FunctionMessage):
            message_type = "FunctionMessage"

        elif isinstance(message, ChatMessage):
            message_type = "ChatMessage"

        else:
            message_type = type(message).__name__

        print(f"TYPE: {message_type}")

        # 1. Main content
        print("\n[CONTENT]")
        pprint(message.content, sort_dicts=False)

        # 2. Message ID
        print("\n[ID]")
        print(message.id)

        # 3. Message name
        print("\n[NAME]")
        print(message.name)

        # 4. AI-specific information
        if isinstance(message, AIMessage):

            print("\n[TOOL CALLS]")
            pprint(message.tool_calls, sort_dicts=False)

            print("\n[INVALID TOOL CALLS]")
            pprint(message.invalid_tool_calls, sort_dicts=False)

            #print("\n[USAGE METADATA]")
            #pprint(message.usage_metadata, sort_dicts=False)

        # 5. Tool-specific information
        if isinstance(message, ToolMessage):

            print("\n[TOOL NAME]")
            print(message.name)

            #print("\n[TOOL CALL ID]")
            #print(message.tool_call_id)

            #print("\n[TOOL STATUS]")
            #print(message.status)

            #print("\n[TOOL ARTIFACT]")
            #pprint(message.artifact, sort_dicts=False)

        # 6. Additional metadata
        #print("\n[RESPONSE METADATA]")
        #pprint(message.response_metadata, sort_dicts=False)

        #print("\n[ADDITIONAL KWARGS]")
        #pprint(message.additional_kwargs, sort_dicts=False)

    # 7. Other agent state information
    print("\n" + "=" * 80)
    print("OTHER AGENT STATE")
    print("=" * 80)

    for key, value in result.items():

        if key != "messages":
            print(f"\n[{key.upper()}]")
            pprint(value, sort_dicts=False)

    print("\n" + "=" * 80)
    print("END OF AGENT RESULT")
    print("=" * 80)

def print_out(input:Any):

    collect_chunks=''
        
    for index, row in enumerate(input):

        if row['type'] == "messages":

            mess_class = row['data'][0]
            metadata  = row['data'][1]

            if isinstance(mess_class, ToolMessage):
                
                None

            if not isinstance(mess_class, ToolMessage):
                
                called_tool = row['data'][0].tool_calls

                if called_tool:
                    print('Tool data: ' + '/n')
                    print(called_tool[0])
                    #print('Subagent name: ' + called_tool[0])

            if isinstance(mess_class, AIMessageChunk) and mess_class.content:

            # collect the AIMessageChuck types 
                collect_chunks = collect_chunks + mess_class.content

                next_record = input[index+1]

            # If all of them were collected and the next is empty than print
                if next_record['data'][0].content == '':
                    print(  "**********Message type********** "   + "\n" + type(mess_class).__name__ + "\n" + 
                            "**********Message content**********" + "\n" + collect_chunks )
                    collect_chunks=''

            elif mess_class.content:
                # It can be:
                #           - AIMessageChunk() - It handled above
                #           - AIMessage()
                #           - ToolMessage()
                #           - HumanMessage()
                print(  "**********Message type********** "   + "\n" + type(mess_class).__name__ + "\n" + 
                        "**********Message content**********" + "\n" + mess_class.content )