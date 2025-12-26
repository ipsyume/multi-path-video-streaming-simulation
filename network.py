# network.py
import random

class NetworkPath:
    def __init__(self, name, bandwidth_mbps, latency_ms):
        self.name = name
        self.bandwidth = bandwidth_mbps  # Mbps
        self.latency = latency_ms        # ms
        self.bytes_sent = 0
        self.total_delay = 0

    def transmit(self, chunk_size_mb):
        """
        Simulate sending a video chunk over this path
        """
        transmission_time = (chunk_size_mb * 8) / self.bandwidth  # seconds
        delay = transmission_time + (self.latency / 1000.0)
        self.bytes_sent += chunk_size_mb
        self.total_delay += delay
        return delay
