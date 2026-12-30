import json
import random
from datetime import datetime, timedelta
from pathlib import Path

USERS = [
    "marcel", "alice", "bob", "allison"
]

UK_IPS = [
    "145.229.100.43", "141.1.128.233", "155.198.170.113", "194.216.43.194", "72.16.198.143", "212.132.169.221", "31.104.160.250",
    "25.97.136.197", "134.191.189.15", "137.205.200.109", "9.132.175.236", "178.23.160.67", "25.87.133.76", "51.130.129.182",
    "90.199.65.126", "48.177.199.69"
]

NON_UK_IPS = [
    "187.8.65.142", "191.208.211.220", "50.71.154.137", "174.89.39.68", "89.94.183.41", "83.112.187.100", "194.95.67.26",
    "79.224.83.78", "187.227.2.112", "187.132.154.167", "77.248.215.123", "145.214.109.103", "85.56.47.182", "150.244.85.29",
    "19.39.144.31", "166.191.118.31"
]

PRIV_IPS = [
    "172.26.11.40", "192.168.170.250", "10.255.183.61", "172.30.111.59", "192.168.59.217", "10.2.3.9", "192.168.136.231", "10.164.239.83",
    "172.26.249.92", "10.102.110.41"
]

INVALID_IPS = [
    "999.124.654.987", "842.310.775.109", "512.908.431.662", "777.004.882.319", "640.519.298.844", "391.763.504.912",
    "485.621.930.277", "903.188.615.440"
]

OUTPUT_PATH = Path("/home/marcel/projects/soc-alert-triage-ml/data/raw/synthetic_logins.json")
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

time_now = datetime(2026, 12, 30, 2, 0, 0)
events = []

for _ in range(300):
    user = random.choice(USERS)
    roll = random.random()
    if roll < 0.75:
        time_now += timedelta(minutes=random.randint(60, 240))
        events.append({
        "ip": random.choice(UK_IPS),
        "user": user,
        "timestamp": time_now.isoformat()
        })

    elif roll < 0.85:
        time_now += timedelta(minutes=random.randint(60, 240))
        events.append({
        "ip": random.choice(PRIV_IPS + INVALID_IPS),
        "user": user,
        "timestamp": time_now.isoformat()
        })

    else:
        time_now += timedelta(minutes=random.randint(60, 240))
        events.append({
            "user": user,
            "ip": random.choice(UK_IPS),
            "timestamp": time_now.isoformat(),
            })

        time_now += timedelta(minutes=random.randint(10, 40))
        events.append({
            "user": user,
            "ip": random.choice(NON_UK_IPS),
            "timestamp": time_now.isoformat(),
            })

events.sort(key=lambda e: e["timestamp"])

with open(OUTPUT_PATH, "w") as f:
    json.dump(events, f, indent=2)

print(f"Saved {len(events)} events to {OUTPUT_PATH}")
