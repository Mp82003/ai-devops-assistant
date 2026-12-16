
from app.tools.system_tools import (
    get_cpu_usage,
    get_memory_usage,
    get_disk_usage,
    get_disk_info,
    get_system_info,
    get_system_health
)


def test_get_cpu_usage():
    result = get_cpu_usage()

    assert "cpu_usage_percent" in result
    assert 0 <= result["cpu_usage_percent"] <= 100


def test_get_memory_usage():
    result = get_memory_usage()

    assert "total_gb" in result
    assert "available_gb" in result
    assert "used_percent" in result


def test_get_disk_usage():
    result = get_disk_usage()

    assert "total_gb" in result
    assert "used_gb" in result
    assert "free_gb" in result


def test_get_disk_info():
    result = get_disk_info()

    assert "total_gb" in result
    assert "free_gb" in result


def test_get_system_info():
    result = get_system_info()

    assert "system" in result
    assert "hostname" in result
    assert "python_version" in result
    assert "cpu_cores" in result


def test_get_system_health():
    result = get_system_health()

    assert "cpu" in result
    assert "memory" in result
    assert "disk" in result
    assert "system_info" in result

