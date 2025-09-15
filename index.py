import os
import time
import random
from pyarrow import Table
import pyarrow.parquet as pq

def generate_satellite_data():
    return {
        "timestamp": time.time(),
        "satellite_id": "SAT-001",
        "latitude": random.uniform(-90, 90),
        "longitude": random.uniform(-180, 180),
        "temperature": random.uniform(-50, 50),
        "radiation_level": random.uniform(0, 5)
    }

if __name__ == "__main__":
    out_dir = os.path.join(os.path.dirname(__file__), "satellite_output")
    os.makedirs(out_dir, exist_ok=True)
    records = [generate_satellite_data() for _ in range(20)]
    cols = {
        "timestamp": [r["timestamp"] for r in records],
        "satellite_id": [r["satellite_id"] for r in records],
        "latitude": [r["latitude"] for r in records],
        "longitude": [r["longitude"] for r in records],
        "temperature": [r["temperature"] for r in records],
        "radiation_level": [r["radiation_level"] for r in records],
    }
    table = Table.from_pydict(cols)
    path = os.path.join(out_dir, f"seed_{int(time.time())}.parquet")
    pq.write_table(table, path)
    print(f"Wrote sample parquet: {path}")

