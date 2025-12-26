# scheduler.py
def multipath_scheduler(paths, chunk_size_mb):
    """
    Simple QUIC-style scheduler:
    Choose path with lowest estimated delay
    """
    best_path = None
    best_delay = float("inf")

    for path in paths:
        est_delay = (chunk_size_mb * 8) / path.bandwidth + path.latency / 1000.0
        if est_delay < best_delay:
            best_delay = est_delay
            best_path = path

    return best_path
