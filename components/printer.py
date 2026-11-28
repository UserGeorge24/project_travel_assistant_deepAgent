from langchain.messages import ToolMessage, AIMessageChunk
from typing import Any

def print_out(input:Any):

    collect_chunks=''
        
    for index, row in enumerate(input):

        if row['type'] == "messages":

            mess_class = row['data'][0]
            metadata  = row['data'][1]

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