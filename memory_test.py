
import psutil
import subprocess
import time

command = ["python3", "parallel.py", "--workers", "4"]

process = subprocess.Popen(command)
main_process = psutil.Process(process.pid)

peak_memory = 0

while process.poll() is None:
    total_memory = 0

    try:
        processes = [main_process] + main_process.children(recursive=True)

        for p in processes:
            try:
                total_memory += p.memory_info().rss
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        peak_memory = max(peak_memory, total_memory)

    except psutil.NoSuchProcess:
        pass

    time.sleep(0.01)

peak_mb = peak_memory / (1024 * 1024)

print("\nMemory measurement completed!")
print(f"Peak combined memory: {peak_mb:.2f} MB")
print(f"Peak combined memory: {peak_mb / 1024:.3f} GB")
