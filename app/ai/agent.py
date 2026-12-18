
import json

from app.ai.llm import get_client, MODEL, SYSTEM_INSTRUCTIONS
from app.ai.mcp_client import list_tools, run_tool


MAX_TOOL_ROUNDS = 5


def build_openai_tools():
    """Convert MCP tools into OpenAI function definitions."""

    mcp_tools = list_tools()

    openai_tools = []

    for tool in mcp_tools:
        openai_tools.append({
            "type": "function",
            "name": tool["name"],
            "description": tool["description"] or "DevOps monitoring tool",
            "parameters": tool["input_schema"],
            "strict": False
        })

    return openai_tools


def ask_devops_agent(user_prompt):
    """Let AI select and execute MCP tools."""

    if not user_prompt or not user_prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    client = get_client()

    tools = build_openai_tools()

    available_tool_names = {
        tool["name"] for tool in tools
    }

    input_items = [
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    for _ in range(MAX_TOOL_ROUNDS):

        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_INSTRUCTIONS,
            input=input_items,
            tools=tools,
            max_output_tokens=600
        )

        # Preserve the AI response for the next interaction.
        input_items.extend(response.output)

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        # No more tools requested: return final AI response.
        if not function_calls:
            return response.output_text

        for call in function_calls:

            if call.name not in available_tool_names:
                result = {
                    "error": "Unknown MCP tool requested"
                }

            else:
                try:
                    arguments = json.loads(call.arguments)

                    result = run_tool(
                        call.name,
                        arguments
                    )

                except Exception as error:
                    result = {
                        "error": str(error)
                    }

            input_items.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": json.dumps(result, default=str)
            })

    return "Maximum tool execution limit reached."


if __name__ == "__main__":

    # Local schema test only. No OpenAI API request.
    tools = build_openai_tools()

    print("AI DevOps Agent initialized.")
    print("Available MCP tools:", len(tools))

    for tool in tools:
        print("-", tool["name"])
