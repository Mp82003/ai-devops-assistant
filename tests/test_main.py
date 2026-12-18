from unittest.mock import patch

from app.main import main


def test_exit_command(capsys):
    with patch("builtins.input", side_effect=["exit"]):
        main()

    output = capsys.readouterr().out

    assert "Goodbye!" in output


def test_empty_input(capsys):
    with patch("builtins.input", side_effect=["", "exit"]):
        main()

    output = capsys.readouterr().out

    assert "Please enter a question." in output


def test_api_request_cancelled(capsys):
    with patch("builtins.input", side_effect=["check CPU", "n", "exit"]):
        with patch("app.main.ask_devops_agent") as mock_agent:
            main()

    output = capsys.readouterr().out

    assert "API request cancelled." in output
    mock_agent.assert_not_called()


def test_successful_query(capsys):
    with patch("builtins.input", side_effect=["check CPU", "y", "exit"]):
        with patch(
            "app.main.ask_devops_agent",
            return_value="CPU usage is 25%"
        ) as mock_agent:
            main()

    output = capsys.readouterr().out

    assert "CPU usage is 25%" in output
    mock_agent.assert_called_once_with("check CPU")
