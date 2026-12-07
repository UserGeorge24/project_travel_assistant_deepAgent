# Travel assistant

This application can be used to search for accomodations, airplanes and experiencies via the following MCPs:

    - Airbnb
    - Kiwi
    - Breckenwander (only just the search_experiences tool is allowed)

# Purpose of the development

The goal of the development was to discover how does the deepagents and langchain agents are working in python enviroment, and use their basic features. Than I used Langsmith for tracking and debugging purposes as well.

## Used techs

### Agents:

    - Deep agent
    - Langchain agent

### MCP servers

    - Used MCPs (MultiServerMCPClient):
    	- Kiwi
    	- Airbnb
    	- BreckenWander

### Model

    - Ollama gpt-oss:20b-cloud (ChatOllama)

### Memory management

    - Short term memory (checkpointer=InMemorySaver())
    - Long term memory:
    	- User-scoped memory (CompositeBackend(), StateBackend() as default and FilesystemBackend() for a permanent and separated user memory)

### Tools

    - MCP delivered tools (some of them were excluded)
    - Deepagent native tools

### Middlewares

    - ModelCallLimitMiddleware() - Set a invoke limit for a model to avoid the overcost effect
    - PIIMiddleware() - Protect the user against the sended credit card data by mistake with built in langchain mechanism

### Future improvements / feature enhancement

    - ModelFallbackMiddleware() - Used for make a robust agent system. The fall back model called if the main is not available or reached the limit
    - Before/after agent/model middleware
