
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from app.ai.agent import (
    build_openai_tools,
    ask_devops_agent,
)


def test_build_openai_tools():
    mock_tools = [
        {
            "name": "cpu_usage",
            "description": "Get CPU usage",
            "input_schema": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    ]

    with patch("app.ai.agent.list_tools", return_value=mock_tools):
        result = build_openai_tools()

    assert len(result) == 1
    assert result[0]["name"] == "cpu_usage"
    assert result[0]["type"] == "function"


def test_empty_prompt():
    with pytest.raises(ValueError, match="Prompt cannot be empty"):
        ask_devops_agent("")


def test_agent_executes_mcp_tool():
    function_call = SimpleNamespace(
        type="function_call",
        name="running_containers",
        arguments="{}",
        call_id="call_123"
    )

    first_response = SimpleNamespace(
        output=[function_call],
        output_text=""
    )

    final_response = SimpleNamespace(
        output=[],
        output_text="There are 2 running containers."
    )

    mock_client = MagicMock()
    mock_client.responses.create.side_effect = [
        first_response,
        final_response
    ]

    with patch("app.ai.agent.get_client", return_value=mock_client), \
         patch(
             "app.ai.agent.build_openai_tools",
             return_value=[{"name": "running_containers"}]
         ), \
         patch(
             "app.ai.agent.run_tool",
             return_value={"running_containers": 2}
         ) as mock_run_tool:

        result = ask_devops_agent("Show running containers")

    assert result == "There are 2 running containers."

    mock_run_tool.assert_called_once_with(
        "running_containers",
        {}
    )

    assert mock_client.responses.create.call_count == 2


def test_agent_rejects_unknown_tool():
    function_call = SimpleNamespace(
        type="function_call",
        name="delete_everything",
        arguments="{}",
        call_id="call_456"
    )

    first_response = SimpleNamespace(
        output=[function_call],
        output_text=""
    )

    final_response = SimpleNamespace(
        output=[],
        output_text="I cannot execute that tool."
    )

    mock_client = MagicMock()
    mock_client.responses.create.side_effect = [
        first_response,
        final_response
    ]

    with patch("app.ai.agent.get_client", return_value=mock_client), \
         patch(
             "app.ai.agent.build_openai_tools",
             return_value=[{"name": "cpu_usage"}]
         ), \
         patch("app.ai.agent.run_tool") as mock_run_tool:

        result = ask_devops_agent("Delete everything")

    assert result == "I cannot execute that tool."
    mock_run_tool.assert_not_called()
