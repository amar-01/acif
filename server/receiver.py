from fastapi import FastAPI, Request
import json
import os
import time

from decryptor import decrypt_payload
from aggregator import aggregate
from node_registry import update_node
from ai_inference import infer_anomaly
from decision_engine import decide_action
from response_executor import log_response
from explainability import explain_anomaly

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
STORAGE_DIR = os.path.join(BASE_DIR, "storage")
os.makedirs(STORAGE_DIR, exist_ok=True)

REALTIME_FILE = os.path.join(STORAGE_DIR, "realtime_scores.json")

@app.post("/ingest")
async def ingest(request: Request):
    encrypted = await request.body()
    decrypted = decrypt_payload(encrypted)
    payload = json.loads(decrypted.decode())

    node_id = payload["node_id"]
    telemetry = payload["telemetry"]

    # Phase 3
    update_node(node_id)
    aggregate(node_id, telemetry)

    # Phase 5
    anomaly_result = infer_anomaly(telemetry)

    # Phase 6
    decision = decide_action(anomaly_result, telemetry)
    log_response(node_id, decision["action"], decision["reason"])

    # Phase 8
    explanation = explain_anomaly(telemetry, anomaly_result["anomaly_score"])

    record = {
        "timestamp": time.time(),
        "node_id": node_id,
        **telemetry,
        **anomaly_result,
        **decision,
        "explanation": explanation["reasons"]
    }

    data = []
    if os.path.exists(REALTIME_FILE):
        try:
            with open(REALTIME_FILE, "r") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []

    data.append(record)

    with open(REALTIME_FILE, "w") as f:
        json.dump(data, f, indent=2)

    return {
        "status": "ok",
        "node_id": node_id,
        "anomaly": anomaly_result["is_anomaly"],
        "score": anomaly_result["anomaly_score"],
        "action": decision["action"]
    }
