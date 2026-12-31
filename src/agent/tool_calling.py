from langchain.messages import HumanMessage, ToolMessage

from src.agent.llm import get_llm

from src.agent.agent_tools import (
    get_dataset_profile,
    get_missing_values,
    get_duplicates,
    get_label_conflicts
)


if __name__ == "__main__":

    llm = get_llm()

    tools = [
    get_dataset_profile,
    get_missing_values,
    get_duplicates,
    get_label_conflicts
    ]

    tools_by_name = {
        tool.name: tool for tool in tools
    }

    llm_with_tools = llm.bind_tools(tools)

    messages = [
        HumanMessage(
            content=(
                "Analyze the dataset. How many rows and columns "
                "does it contain? Which columns have missing values? "
                "Are there any duplicate CVE identifiers or "
                "conflicting severity labels?"
            )
        )
    ]

    response = llm_with_tools.invoke(messages)

    messages.append(response)

    print("Tool calls:")
    print(response.tool_calls)

    if not response.tool_calls:
        raise RuntimeError("The model did not request a tool.")

    tool_cache = {}

    for tool_call in response.tool_calls:

        tool_name = tool_call["name"]
        tool_args = tool_call["args"]

        if tool_name not in tools_by_name:
            raise ValueError(f"Unknown tool: {tool_name}")

        if tool_args:
            raise ValueError("Unexpected tool arguments.")

        if tool_name in tool_cache:

            print(f"Using cached result: {tool_name}")

            tool_content = tool_cache[tool_name]

        else:

            print(f"Executing tool: {tool_name}")

            selected_tool = tools_by_name[tool_name]

            tool_result = selected_tool.invoke(tool_call)

            tool_content = tool_result.content

            tool_cache[tool_name] = tool_content

        tool_message = ToolMessage(
            content=tool_content,
            tool_call_id=tool_call["id"],
            name=tool_name
        )

        messages.append(tool_message)

    final_response = llm.invoke(messages)

    print("\nFinal answer:")
    print(final_response.content)