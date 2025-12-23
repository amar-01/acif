import os
import json

STORAGE_FILE = "storage/telemetry_by_node.json"
os.makedirs("storage", exist_ok=True)

def load_data():
    if os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(STORAGE_FILE, "w") as f:
        json.dump(data, f, indent=2)

def aggregate(node_id, telemetry):
    data = load_data()

    if node_id not in data:
        data[node_id] = []

    data[node_id].append(telemetry)
    save_data(data)
