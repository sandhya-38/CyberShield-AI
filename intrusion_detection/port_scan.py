from collections import defaultdict
from datetime import datetime

# Store accessed ports for each IP
port_scan_tracker = defaultdict(list)

# Number of different ports within the time window to consider a scan
PORT_SCAN_THRESHOLD = 20

# Time window (seconds)
TIME_WINDOW = 10


def detect_port_scan(src_ip, dst_port):
    current_time = datetime.now()

    # Save destination port and timestamp
    port_scan_tracker[src_ip].append((dst_port, current_time))

    # Remove old entries
    port_scan_tracker[src_ip] = [
        (port, time)
        for port, time in port_scan_tracker[src_ip]
        if (current_time - time).seconds <= TIME_WINDOW
    ]

    # Count unique destination ports
    unique_ports = {
        port
        for port, _ in port_scan_tracker[src_ip]
    }

    # Detect possible port scan
    if len(unique_ports) >= PORT_SCAN_THRESHOLD:
        return True

    return False