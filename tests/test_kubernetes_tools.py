
from unittest.mock import patch

from app.tools.kubernetes_tools import (
    check_kubernetes_status,
    get_all_pods,
    get_all_nodes,
    get_all_deployments,
)


def test_kubernetes_status_connected():
    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value="Kubernetes control plane is running"
    ):
        result = check_kubernetes_status()

    assert result["kubernetes_status"] == "connected"


def test_kubernetes_status_unavailable():
    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value={"error": "Connection refused"}
    ):
        result = check_kubernetes_status()

    assert result["kubernetes_status"] == "unavailable"


def test_get_all_pods():
    output = (
        '{"items": [{"metadata": {"name": "web", "namespace": "default"}, '
        '"status": {"phase": "Running"}, '
        '"spec": {"nodeName": "minikube"}}]}'
    )

    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value=output
    ):
        result = get_all_pods()

    assert result["total_pods"] == 1
    assert result["pods"][0]["name"] == "web"
    assert result["pods"][0]["status"] == "Running"


def test_get_all_pods_error():
    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value={"error": "Connection refused"}
    ):
        result = get_all_pods()

    assert "error" in result


def test_get_all_nodes():
    output = (
        '{"items": [{"metadata": {"name": "minikube"}, '
        '"status": {"conditions": [{"type": "Ready", "status": "True"}], '
        '"nodeInfo": {"kubeletVersion": "v1.35.1"}}}]}'
    )

    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value=output
    ):
        result = get_all_nodes()

    assert result["total_nodes"] == 1
    assert result["nodes"][0]["name"] == "minikube"
    assert result["nodes"][0]["status"] == ["Ready"]


def test_get_all_deployments():
    output = (
        '{"items": [{"metadata": {"name": "web", "namespace": "default"}, '
        '"spec": {"replicas": 3}, '
        '"status": {"readyReplicas": 3}}]}'
    )

    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value=output
    ):
        result = get_all_deployments()

    assert result["total_deployments"] == 1
    assert result["deployments"][0]["desired_replicas"] == 3
    assert result["deployments"][0]["ready_replicas"] == 3


def test_get_all_deployments_error():
    with patch(
        "app.tools.kubernetes_tools.run_kubectl_command",
        return_value={"error": "Connection refused"}
    ):
        result = get_all_deployments()

    assert "error" in result
