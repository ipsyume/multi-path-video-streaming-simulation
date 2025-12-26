# Multi-Path Video Streaming Simulation (QUIC-style)

This project implements a Python-based simulation of multi-path video streaming
inspired by QUIC transport mechanisms. Multiple network paths with different
latency and bandwidth characteristics are modeled, and video chunks are
dynamically scheduled across paths to minimize end-to-end delay.

## Motivation
Next-generation networks such as Wi-Fi 7/8, 5G/6G, and MEC-based systems require
efficient multi-path transport to support low-latency and high-throughput
multimedia streaming. This project explores these concepts through simulation.

## Key Features
- Multi-path transmission over heterogeneous network paths
- QUIC-style path scheduling based on estimated delay
- End-to-end latency and throughput analysis
- Path utilization visualization

## Results
The simulation produces:
- Per-chunk end-to-end latency
- Average streaming throughput
- Load distribution across network paths

Example outputs are provided in the `plots/` directory.

## Technologies
- Python
- Matplotlib

## Relevance
This project demonstrates core concepts in multimedia networking, edge computing,
and intelligent communication systems, relevant to Wi-Fi 7/8, 5G/6G, and MEC-based
video streaming research.
