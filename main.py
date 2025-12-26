# main.py
import os
from network import NetworkPath
from scheduler import multipath_scheduler
from analysis import plot_latency, plot_throughput, plot_path_utilization

# Ensure output directory
os.makedirs("plots", exist_ok=True)

# Define network paths (simulating Wi-Fi + 5G)
path_wifi = NetworkPath("WiFi", bandwidth_mbps=50, latency_ms=20)
path_5g = NetworkPath("5G", bandwidth_mbps=100, latency_ms=40)

paths = [path_wifi, path_5g]

# Simulated video
NUM_CHUNKS = 120
CHUNK_SIZE_MB = 1.0  # each chunk = 1MB

latencies = []
total_time = 0

print("Starting multi-path video streaming simulation...\n")

for i in range(NUM_CHUNKS):
    selected_path = multipath_scheduler(paths, CHUNK_SIZE_MB)
    delay = selected_path.transmit(CHUNK_SIZE_MB)

    latencies.append(delay)
    total_time += delay

    print(f"Chunk {i+1:03d} sent via {selected_path.name} | delay={delay:.3f}s")

total_data = NUM_CHUNKS * CHUNK_SIZE_MB

print("\nSimulation Complete")
print(f"Total data streamed: {total_data} MB")
print(f"Total streaming time: {total_time:.2f} s")
print(f"Average throughput: {total_data / total_time:.2f} MB/s")

# Plots
plot_latency(latencies)
plot_throughput(total_data, total_time)
plot_path_utilization(paths)

print("\nPlots saved in /plots/")
