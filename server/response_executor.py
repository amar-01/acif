import json
import os
import time

LOG_FILE = "storage/response_log.json"
os.makedirs("storage", exist_ok=True)

def log_response(node_id, action, reason):
    entry = {
        "timestamp": time.time(),
        "node_id": node_id,
        "action": action,
        "reason": reason
    }

    data = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            data = json.load(f)

    data.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=2)

    return entry
