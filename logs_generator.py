"""
Project: NetTrace-80 | Component: Log Generator
ELI5: The machine that makes up 'fake' visitors so we have something to practice on.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_logs(filename="access_logs.csv"):
    print(f"\n[START] 🏗️  Building a fake digital world in '{filename}'...")
    
    records = 2500
    # A list of normal neighbor IPs and one 'Bully' IP
    ips = [f"192.168.1.{i}" for i in range(10, 50)] + ["45.77.12.1", "103.21.4.5"]
    # Places visitors can go on our website
    endpoints = ["/login", "/dashboard", "/api/v1/user", "/wp-admin", "/etc/passwd", "/config"]
    
    data = []
    base_time = datetime.now()

    print(f"-> Creating {records} fake visitors. Please wait...")

    for i in range(records):
        ip = random.choice(ips)
        
        # ELI5: If the visitor is the 'Bully' (45.77.12.1), make them fail their login a lot
        if ip == "45.77.12.1":
            # 90% of the time, the bully gets a 'Wrong Password' (401)
            status = 401 if random.random() > 0.1 else 200
        else:
            # Normal visitors usually get in fine (200), but sometimes get lost (404)
            status = random.choice([200, 200, 200, 404, 500])
        
        data.append({
            "timestamp": (base_time - timedelta(minutes=random.randint(0, 1440))).strftime('%Y-%m-%d %H:%M:%S'),
            "source_ip": ip,
            "method": random.choice(["GET", "POST"]),
            "endpoint": random.choice(endpoints),
            "status": status,
            "latency_ms": random.randint(10, 2000)
        })

    # Turn our list into a Pandas Table
    df = pd.DataFrame(data)

    # ELI5: Oops! Let's 'accidentally' spill some coffee on the data.
    # We will delete the speed (latency) for 10 random rows so we have holes to fix.
    df.loc[df.sample(10).index, 'latency_ms'] = np.nan
    print("-> Added 10 'holes' (missing data) for cleaning practice.")

    # Save it to the hard drive
    df.to_csv(filename, index=False)
    
    print(f"[FINISH] ✅ Success! '{filename}' is ready for analysis.")

if __name__ == "__main__":
    generate_logs()