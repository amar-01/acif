from fastapi import FastAPI
import json
import os
import time

app = FastAPI()
os.makedirs("storage", exist_ok=True)
LOG_FILE = "storage/actions_log.json"

def log_action(entry):
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []
    data.append(entry)
    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.post("/approve")
def approve_action(node_id: str, pid: int, action: str):
    entry = {
        "node_id": node_id,
        "pid": pid,
        "action": action,
        "approved_at": time.time()
    }
    log_action(entry)
    return {"status": "approved", "entry": entry}
