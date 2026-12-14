
import psutil
import json
import platform


def get_cpu_usage():
    cpu_percent = psutil.cpu_percent(interval=1)
    return {"cpu_usage_percent": cpu_percent}


def get_memory_usage():
    memory = psutil.virtual_memory()
    return {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "used_percent": memory.percent
    }


def get_disk_usage():
    disk = psutil.disk_usage("/")
    return {
        "total_gb": round(disk.total / (1024 ** 3), 2),
        "used_gb": round(disk.used / (1024 ** 3), 2),
        "free_gb": round(disk.free / (1024 ** 3), 2),
        "used_percent": disk.percent
    }


# Define this function BEFORE get_system_health()
def get_system_info():
    return {
        "system": platform.system(),
        "hostname": platform.node(),
        "python_version": platform.python_version(),
        "cpu_cores": psutil.cpu_count()
    }


def get_system_health():
    return {
        "cpu": get_cpu_usage(),
        "memory": get_memory_usage(),
        "disk": get_disk_usage(),
        "system_info": get_system_info()
    }


if __name__ == "__main__":
    system_data = get_system_health()
    print(json.dumps(system_data, indent=4))

