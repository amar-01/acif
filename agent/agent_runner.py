import os
import time
import json

from config import SAMPLING_INTERVAL, OUTPUT_DIR, NODE_ID
from collector import collect_system_metrics
from process_monitor import collect_process_metrics
from network_monitor import collect_network_metrics
from feature_builder import build_feature_vector, save_features
from encryptor import encrypt_payload
from sender import send_payload

SERVER_URL = "http://127.0.0.1:8000/ingest"

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    history = []

    print(f"[ACIF] Agent started | NODE_ID = {NODE_ID}")

    while True:
        system = collect_system_metrics()
        process_count = collect_process_metrics()
        network = collect_network_metrics()

        feature = build_feature_vector(system, network, process_count)

        payload = {
            "node_id": NODE_ID,
            "telemetry": feature
        }

        history.append(feature)
        save_features(history, OUTPUT_DIR)

        encrypted = encrypt_payload(json.dumps(payload).encode())
        status = send_payload(encrypted, SERVER_URL)

        print(f"[✓] Node {NODE_ID} sent telemetry | HTTP {status}")
        time.sleep(SAMPLING_INTERVAL)

if __name__ == "__main__":
    main()
