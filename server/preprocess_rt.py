import numpy as np

FEATURE_COLUMNS = [
    "cpu", "memory", "disk",
    "bytes_sent", "bytes_recv",
    "packets_sent", "packets_recv",
    "process_count"
]

def extract_features(telemetry: dict):
    return np.array(
        [telemetry[col] for col in FEATURE_COLUMNS],
        dtype=np.float32
    )
