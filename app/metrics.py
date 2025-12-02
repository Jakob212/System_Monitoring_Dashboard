import psutil
import platform
import time
from typing import List, Dict, Any


def get_uptime_seconds() -> int:
    boot_time = psutil.boot_time()
    return int(time.time() - boot_time)


def get_top_processes(limit: int = 5) -> List[Dict[str, Any]]:
    processes = []
    for proc in psutil.process_iter(attrs=["pid", "name", "cpu_percent", "memory_percent"]):
        try:
            info = proc.info
            processes.append(
                {
                    "pid": info["pid"],
                    "name": info["name"],
                    "cpu_percent": info["cpu_percent"],
                    "memory_percent": info["memory_percent"],
                }
            )
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    processes.sort(key=lambda p: p["cpu_percent"], reverse=True)
    return processes[:limit]


def get_system_metrics() -> Dict[str, Any]:
    cpu_percent = psutil.cpu_percent(interval=0.2)
    virtual_mem = psutil.virtual_memory()
    disk_usage = psutil.disk_usage("/")
    net_io = psutil.net_io_counters()

    return {
        "platform": platform.system(),
        "platform_release": platform.release(),
        "cpu_percent": cpu_percent,
        "cpu_count_logical": psutil.cpu_count(logical=True),
        "memory_total_mb": round(virtual_mem.total / (1024**2), 1),
        "memory_used_mb": round(virtual_mem.used / (1024**2), 1),
        "memory_percent": virtual_mem.percent,
        "disk_total_gb": round(disk_usage.total / (1024**3), 2),
        "disk_used_gb": round(disk_usage.used / (1024**3), 2),
        "disk_percent": disk_usage.percent,
        "net_bytes_sent_mb": round(net_io.bytes_sent / (1024**2), 2),
        "net_bytes_recv_mb": round(net_io.bytes_recv / (1024**2), 2),
        "uptime_seconds": get_uptime_seconds(),
        "top_processes": get_top_processes(),
    }
