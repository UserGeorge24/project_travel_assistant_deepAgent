def select_tools(
    tools,
    include=None,
    exclude=None
):

    if include is not None:
        return [
            tool for tool in tools
            if tool.name in include
        ]

    if exclude is not None:
        return [
            tool for tool in tools
            if tool.name not in exclude
        ]

    return tools