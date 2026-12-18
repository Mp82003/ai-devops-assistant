
from mcp.server import MCPServer

from app.tools.system_tools import (
    get_system_health,
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
)

from app.tools.docker_tools import (
    check_docker_status,
    get_all_containers,
    get_running_containers,
)

from app.tools.kubernetes_tools import (
    check_kubernetes_status,
    get_all_pods,
    get_all_nodes,
    get_all_deployments,
)


mcp = MCPServer("AI DevOps Assistant")


# System monitoring tools

@mcp.tool()
def system_health():
    """Get overall system health information."""
    return get_system_health()


@mcp.tool()
def cpu_usage():
    """Get current CPU utilization."""
    return get_cpu_usage()


@mcp.tool()
def memory_usage():
    """Get current RAM utilization."""
    return get_memory_usage()


@mcp.tool()
def disk_usage():
    """Get current disk utilization."""
    return get_disk_usage()


# Docker monitoring tools

@mcp.tool()
def docker_status():
    """Check whether Docker daemon is accessible."""
    return check_docker_status()


@mcp.tool()
def all_containers():
    """Get information about all Docker containers."""
    return get_all_containers()


@mcp.tool()
def running_containers():
    """Get information about running Docker containers."""
    return get_running_containers()


# Kubernetes monitoring tools

@mcp.tool()
def kubernetes_status():
    """Check Kubernetes cluster connectivity."""
    return check_kubernetes_status()


@mcp.tool()
def all_pods():
    """Get pods from all Kubernetes namespaces."""
    return get_all_pods()


@mcp.tool()
def all_nodes():
    """Get Kubernetes node information."""
    return get_all_nodes()


@mcp.tool()
def all_deployments():
    """Get deployments from all Kubernetes namespaces."""
    return get_all_deployments()


if __name__ == "__main__":
    mcp.run()
