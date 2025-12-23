import pandas as pd

def build_feature_vector(system, network, process_count):
    return {
        "cpu": system["cpu"],
        "memory": system["memory"],
        "disk": system["disk"],
        "bytes_sent": network["bytes_sent"],
        "bytes_recv": network["bytes_recv"],
        "packets_sent": network["packets_sent"],
        "packets_recv": network["packets_recv"],
        "process_count": process_count,
        "timestamp": system["timestamp"]
    }

def save_features(data, output_dir):
    df = pd.DataFrame(data)
    df.to_json(f"{output_dir}/telemetry.json", indent=2)
    df.to_csv(f"{output_dir}/telemetry.csv", index=False)
