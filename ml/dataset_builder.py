import json
import pandas as pd

def load_telemetry(path="server/storage/telemetry_by_node.json"):
    with open(path, "r") as f:
        data = json.load(f)

    rows = []
    for node_id, samples in data.items():
        for sample in samples:
            sample["node_id"] = node_id
            rows.append(sample)

    return pd.DataFrame(rows)
