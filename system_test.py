import psutil

cpu = psutil.cpu_percent(interval=1)

print(f"CPU Usage: {cpu}%")

ram = psutil.virtual_memory()

print(f"RAM Usage: {ram.percent}%")

disk = psutil.disk_usage("/")

print(f"Disk Usage: {disk.percent}%")
