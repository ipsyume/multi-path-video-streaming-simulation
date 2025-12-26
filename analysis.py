# analysis.py
import matplotlib.pyplot as plt
import os

def plot_latency(latencies):
    plt.figure()
    plt.plot(latencies, label="Chunk Latency (s)")
    plt.xlabel("Chunk Index")
    plt.ylabel("Latency (seconds)")
    plt.title("End-to-End Chunk Latency")
    plt.legend()
    plt.tight_layout()
    plt.savefig("plots/latency.png")
    plt.close()

def plot_throughput(total_mb, total_time):
    throughput = total_mb / total_time
    plt.figure()
    plt.bar(["Throughput"], [throughput])
    plt.ylabel("MB/s")
    plt.title("Average Streaming Throughput")
    plt.tight_layout()
    plt.savefig("plots/throughput.png")
    plt.close()

def plot_path_utilization(paths):
    names = [p.name for p in paths]
    usage = [p.bytes_sent for p in paths]

    plt.figure()
    plt.bar(names, usage)
    plt.xlabel("Network Path")
    plt.ylabel("Total Data Sent (MB)")
    plt.title("Multi-Path Utilization")
    plt.tight_layout()
    plt.savefig("plots/path_utilization.png")
    plt.close()
