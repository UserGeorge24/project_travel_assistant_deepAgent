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

    - Short term memory (InMemorySaver())
    - Long term memory:
    	- User-scoped memory (CompositeBackend(), StateBackend() as default and FilesystemBackend() for a permanent and separated user memory)

## Tools

    - Exclude tools from langchain agent
