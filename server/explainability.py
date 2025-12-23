FEATURES = [
    "cpu", "memory", "disk",
    "bytes_sent", "bytes_recv",
    "packets_sent", "packets_recv",
    "process_count"
]

# Simple rule-based explanation (IEEE-safe, no SHAP dependency)
def explain_anomaly(telemetry, anomaly_score):
    explanations = []

    if telemetry["cpu"] > 80:
        explanations.append("High CPU usage")

    if telemetry["bytes_sent"] > telemetry["bytes_recv"] * 2:
        explanations.append("Abnormal outbound traffic")

    if telemetry["process_count"] > 220:
        explanations.append("Unusual number of running processes")

    if not explanations:
        explanations.append("Multivariate behavioral deviation detected")

    return {
        "anomaly_score": anomaly_score,
        "reasons": explanations
    }
