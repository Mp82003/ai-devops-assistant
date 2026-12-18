
import subprocess
import json
import logging


logger = logging.getLogger(__name__)


def run_docker_command(command):
    """Execute a read-only Docker CLI command."""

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
        logger.exception("Docker CLI not found")
        return {"error": "Docker CLI is not installed or not in PATH"}

    except subprocess.TimeoutExpired:
        logger.exception("Docker command timed out")
        return {"error": "Docker command timed out"}

    except subprocess.CalledProcessError as error:
        logger.error("Docker command failed: %s", error.stderr)
        return {"error": "Docker command failed"}


def check_docker_status():
    """Check whether Docker daemon is accessible."""

    result = run_docker_command(["docker", "info"])

    if isinstance(result, dict):
        return {
            "docker_status": "unavailable",
            "error": result["error"]
        }

    return {
        "docker_status": "running",
        "message": "Docker daemon is accessible"
    }


def get_all_containers():
    """Return information about all containers."""

    output = run_docker_command([
        "docker",
        "ps",
        "-a",
        "--format",
        "{{json .}}"
    ])

    if isinstance(output, dict):
        return output

    containers = []

    for line in output.splitlines():
        if line.strip():
            containers.append(json.loads(line))

    logger.info("Collected information about %s containers", len(containers))

    return {
        "total_containers": len(containers),
        "containers": containers
    }


def get_running_containers():
    """Return information about running containers."""

    output = run_docker_command([
        "docker",
        "ps",
        "--format",
        "{{json .}}"
    ])

    if isinstance(output, dict):
        return output

    containers = []

    for line in output.splitlines():
        if line.strip():
            containers.append(json.loads(line))

    logger.info("Collected information about %s running containers", len(containers))

    return {
        "running_containers": len(containers),
        "containers": containers
    }


if __name__ == "__main__":

    print("\nDocker Status:")
    print(json.dumps(check_docker_status(), indent=4))

    print("\nAll Containers:")
    print(json.dumps(get_all_containers(), indent=4))

    print("\nRunning Containers:")
    print(json.dumps(get_running_containers(), indent=4))
