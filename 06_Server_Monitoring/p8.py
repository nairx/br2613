import psutil 
processes = []
for p in psutil.process_iter(['pid','name']):
    memory = p.memory_info().rss / (1024 * 1024)
    processes.append({
        "PID":p.info["pid"],
        "Process":p.info["name"],
        "Memory(MB)":round(memory,2)
    })
for p in processes[:10]:
    if p["Memory(MB)"] > 0:
        print(p)