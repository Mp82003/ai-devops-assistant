
import psutil
import json
import platform
import logging
import os


# Create logs directory
os.makedirs("logs", exist_ok=True)


# Configure application logging
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

logger = logging.getLogger(__name__)


def get_cpu_usage():
    """Return CPU utilization percentage."""
    try:
        cpu_percent = psutil.cpu_percent(interval=1)

        logger.info("CPU information collected")

        return {
            "cpu_usage_percent": cpu_percent
        }

    except Exception:
        logger.exception("Failed to collect CPU information")
        return {"error": "Unable to collect CPU information"}


def get_memory_usage():
    """Return RAM utilization information."""
    try:
        memory = psutil.virtual_memory()

        logger.info("Memory information collected")

        return {
            "total_gb": round(memory.total / (1024 ** 3), 2),
            "available_gb": round(memory.available / (1024 ** 3), 2),
            "used_percent": memory.percent
        }

    except Exception:
        logger.exception("Failed to collect memory information")
        return {"error": "Unable to collect memory information"}


def get_disk_usage():
    """Return disk utilization information."""
    try:
        disk = psutil.disk_usage("/")

        logger.info("Disk information collected")

        return {
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "used_gb": round(disk.used / (1024 ** 3), 2),
            "free_gb": round(disk.free / (1024 ** 3), 2),
            "used_percent": disk.percent
        }

    except PermissionError:
        logger.exception("Disk permission denied")
        return {"error": "Permission denied while accessing disk"}

    except OSError:
        logger.exception("Disk operation failed")
        return {"error": "Unable to retrieve disk information"}


def get_disk_info():
    """Return total and free disk space."""
    try:
        disk = psutil.disk_usage("/")

        return {
            "total_gb": round(disk.total / (1024 ** 3), 2),
            "free_gb": round(disk.free / (1024 ** 3), 2)
        }

    except PermissionError:
        logger.exception("Disk permission denied")
        return {"error": "Permission denied while accessing disk"}

    except OSError:
        logger.exception("Disk operation failed")
        return {"error": "Unable to retrieve disk information"}


def get_system_info():
    """Return operating system information."""
    try:
        return {
            "system": platform.system(),
            "hostname": platform.node(),
            "python_version": platform.python_version(),
            "cpu_cores": psutil.cpu_count()
        }

    except Exception:
        logger.exception("Failed to collect system information")
        return {"error": "Unable to collect system information"}


def get_system_health():
    """Collect complete system health information."""

    logger.info("System health monitoring started")

    health_data = {
        "cpu": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage(),
        "system_info": get_system_info()
    }

    logger.info("System health monitoring completed")

    return health_data


if __name__ == "__main__":

    system_data = get_system_health()

    print("\nSystem Health Report:")
    print(json.dumps(system_data, indent=4))

    print("\nAdditional Disk Information:")
    print(json.dumps(get_disk_info(), indent=4))

    logger.info("System health report generated successfully")

