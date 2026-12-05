# Used techs

## Agents:

    	- Deep agents (create_deep_agent())
    	- Subagents (subagents: Sequence[SubAgent | CompiledSubAgent | AsyncSubAgent])

## MCP servers

    - Used library: MultiServerMCPClient()
    - Used MCPs:
    	- Kiwi
    	- Airbnb
    	- BreckenWander

## Model

    - Ollama gpt-oss:20b-cloud with langchain_ollama

## Memory management

    - Short term memory (checkpointer=InMemorySaver())
    - Long term memory:
    	- User-scoped memory (CompositeBackend(), StateBackend() as default and FilesystemBackend() for a permanent and separated user memory)

## Tools

    - Exclude tools from langchain agent
    - Deepagent native tools

## Middlewares

    - ModelFallbackMiddleware() - Used for make a robust agent system. The fall back model called if the main is not available or       reached the limit
    - ModelCallLimitMiddleware() - Set a invoke limit for a model to avoid the overcost effect
    - PIIMiddleware() - Protect the user against the sended credit card data by mistake with built in langchain mechanism
