import psutil
from time import sleep
while True:
    cpu = psutil.cpu_percent(interval=1)
    if cpu > 80:
        print(f"Warning: High CPU Usage",cpu)
    sleep(2)