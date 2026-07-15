import pandas as pd
import random
import os

rows = []

attack_types = [
    "Normal",
    "Port Scan",
    "Brute Force",
    "DDoS"
]

for i in range(5000):

    duration = random.randint(1, 100)

    packets = random.randint(10, 500)

    bytes_sent = random.randint(100, 50000)

    protocol = random.choice([6, 17])   # TCP=6 UDP=17

    label = random.choice(attack_types)

    rows.append([
        duration,
        packets,
        bytes_sent,
        protocol,
        label
    ])

df = pd.DataFrame(

    rows,

    columns=[
        "duration",
        "packets",
        "bytes",
        "protocol",
        "label"
    ]

)

os.makedirs("dataset", exist_ok=True)

df.to_csv(
    "dataset/network_traffic.csv",
    index=False
)

print("=" * 50)
print("Dataset Generated Successfully")
print("Location : dataset/network_traffic.csv")
print("Total Rows :", len(df))
print("=" * 50)