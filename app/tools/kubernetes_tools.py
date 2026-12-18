
import subprocess
import json
import logging


logger = logging.getLogger(__name__)


def run_kubectl_command(command):
    """Execute a read-only kubectl command."""

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=True
        )

        return result.stdout.strip()

    except FileNotFoundError:
        logger.exception("kubectl not found")
        return {"error": "kubectl is not installed or not in PATH"}

    except subprocess.TimeoutExpired:
        logger.exception("kubectl command timed out")
        return {"error": "kubectl command timed out"}

    except subprocess.CalledProcessError as error:
        logger.error("kubectl command failed: %s", error.stderr)
        return {"error": error.stderr.strip() or "kubectl command failed"}


def check_kubernetes_status():
    """Check Kubernetes cluster connectivity."""

    result = run_kubectl_command(["kubectl", "cluster-info"])

    if isinstance(result, dict):
        return {
            "kubernetes_status": "unavailable",
            "error": result["error"]
        }

    return {
        "kubernetes_status": "connected",
        "message": "Kubernetes cluster is accessible"
    }


def get_all_pods():
    """Get pods from all namespaces."""

    output = run_kubectl_command([
        "kubectl", "get", "pods", "-A", "-o", "json"
    ])

    if isinstance(output, dict):
        return output

    data = json.loads(output)
    pods = []

    for item in data.get("items", []):
        pods.append({
            "name": item["metadata"]["name"],
            "namespace": item["metadata"].get("namespace"),
            "status": item.get("status", {}).get("phase"),
            "node": item.get("spec", {}).get("nodeName")
        })

    logger.info("Collected information about %s pods", len(pods))

    return {
        "total_pods": len(pods),
        "pods": pods
    }


def get_all_nodes():
    """Get Kubernetes node information."""

    output = run_kubectl_command([
        "kubectl", "get", "nodes", "-o", "json"
    ])

    if isinstance(output, dict):
        return output

    data = json.loads(output)
    nodes = []

    for item in data.get("items", []):
        nodes.append({
            "name": item["metadata"]["name"],
            "status": [
                condition["type"]
                for condition in item.get("status", {}).get("conditions", [])
                if condition.get("type") == "Ready"
                and condition.get("status") == "True"
            ],
            "kubelet_version": item.get("status", {}).get(
                "nodeInfo", {}
            ).get("kubeletVersion")
        })

    return {
        "total_nodes": len(nodes),
        "nodes": nodes
    }


def get_all_deployments():
    """Get deployments from all namespaces."""

    output = run_kubectl_command([
        "kubectl", "get", "deployments", "-A", "-o", "json"
    ])

    if isinstance(output, dict):
        return output

    data = json.loads(output)
    deployments = []

    for item in data.get("items", []):
        spec = item.get("spec", {})
        status = item.get("status", {})

        deployments.append({
            "name": item["metadata"]["name"],
            "namespace": item["metadata"].get("namespace"),
            "desired_replicas": spec.get("replicas", 1),
            "ready_replicas": status.get("readyReplicas", 0)
        })

    return {
        "total_deployments": len(deployments),
        "deployments": deployments
    }


if __name__ == "__main__":

    print("\nKubernetes Status:")
    print(json.dumps(check_kubernetes_status(), indent=4))

    print("\nAll Pods:")
    print(json.dumps(get_all_pods(), indent=4))

    print("\nAll Nodes:")
    print(json.dumps(get_all_nodes(), indent=4))

    print("\nAll Deployments:")
    print(json.dumps(get_all_deployments(), indent=4))
