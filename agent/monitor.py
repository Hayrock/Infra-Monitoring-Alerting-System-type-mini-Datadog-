import psutil
import subprocess
from networking import check_port
from logs import readind_log


def check_cpu(threshold: float) -> str:
    percent = psutil.cpu_percent(interval=1, percpu=False)
    alert = "HIGH !" if percent > threshold else ""
    return f"CPU: {percent}% {alert}"


def check_ram(threshold: float) -> str:
    total, available, percent, used, free, active, inactive, buffers, cached, shared, slab = psutil.virtual_memory()
    total = float(total) / 1_000_000_000
    used = float(used) / 1_000_000_000
    alert = "HIGH !" if percent > threshold else ""
    return (f"RAM: {total:.3f}/{used:.3f} Gb ({percent}%) {alert}")


def check_disk(threshold: float) -> str:
    total, used, free, percent = psutil.disk_usage('/')
    total = float(total) / 1_000_000_000
    used = float(used) / 1_000_000_000
    alert = "HIGH !" if percent > threshold else ""
    return (f"DISK: {total:.3f}/{used:.3f} Gb ({percent}%) {alert}")


def main() -> None:
    print(check_cpu(80.0))
    print(check_ram(80.0))
    print(check_disk(80.0))
    check_port()
    readind_log()


if __name__ == "__main__":
    main()
