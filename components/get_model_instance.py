from langchain.agents import create_agent
from langchain_ollama import ChatOllama
import os

# get back a Ollama model
def init_ollama_gpt_model() -> ChatOllama:
    return ChatOllama(
        model= "gpt-oss:20b-cloud", #"qwen2.5:3b", #"llama3.1:8b", #"gpt-oss:20b",
        temperature=0.1, # Set a randomnes higher
        num_predict=2048, # Set a limit on the number of tokens to generate
        num_ctx=8192, # Set a limit on the number of tokens in the context 
        api_key=os.getenv("OLLAMA_API_KEY")
    )