from unittest.mock import patch

from app.tools.docker_tools import (
    check_docker_status,
    get_all_containers,
    get_running_containers,
)


def test_check_docker_status_running():
    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value="Docker info"
    ):
        result = check_docker_status()

    assert result["docker_status"] == "running"


def test_check_docker_status_unavailable():
    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value={"error": "Docker command failed"}
    ):
        result = check_docker_status()

    assert result["docker_status"] == "unavailable"


def test_get_all_containers():
    docker_output = (
        '{"ID":"abc123","Names":"web","State":"running"}\n'
        '{"ID":"def456","Names":"db","State":"exited"}'
    )

    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value=docker_output
    ):
        result = get_all_containers()

    assert result["total_containers"] == 2
    assert result["containers"][0]["Names"] == "web"
    assert result["containers"][1]["State"] == "exited"


def test_get_all_containers_error():
    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value={"error": "Docker command failed"}
    ):
        result = get_all_containers()

    assert "error" in result


def test_get_running_containers():
    docker_output = (
        '{"ID":"abc123","Names":"web","State":"running"}'
    )

    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value=docker_output
    ):
        result = get_running_containers()

    assert result["running_containers"] == 1
    assert result["containers"][0]["Names"] == "web"


def test_get_running_containers_empty():
    with patch(
        "app.tools.docker_tools.run_docker_command",
        return_value=""
    ):
        result = get_running_containers()

    assert result["running_containers"] == 0
    assert result["containers"] == []
