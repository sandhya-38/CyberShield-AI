import os

BLOCKED_IPS_FILE = "logs/blocked_ips.txt"

os.makedirs("logs", exist_ok=True)


def block_ip(ip_address):

    with open(BLOCKED_IPS_FILE, "a") as file:
        file.write(ip_address + "\n")

    print(f"🚫 IP Blocked (Simulation): {ip_address}")