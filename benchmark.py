import requests
import time

def run_benchmark(url, label):
    print(f"--- Testare {label} ---")
    latencies = []
    for _ in range(5):
        start = time.perf_counter()
        response = requests.get(url)
        end = time.perf_counter()
        
        latency = (end - start) * 1000
        latencies.append(latency)
        print(f"Cerere finalizată în: {latency:.2f} ms")
    
    avg = sum(latencies) / len(latencies)
    print(f"Media latenței pentru {label}: {avg:.2f} ms\n")

# Edge node testing
run_benchmark("http://127.0.0.1:8000/process/user_1", "Arhitectura Low-Latency (Edge)")