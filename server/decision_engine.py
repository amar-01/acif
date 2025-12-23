def decide_action(anomaly_result, telemetry):
    if not anomaly_result["is_anomaly"]:
        return {"action": "NONE", "reason": "Normal behavior"}

    # Simple policy (can expand later)
    if telemetry["cpu"] > 85:
        return {
            "action": "KILL_PROCESS",
            "reason": "Abnormal CPU usage detected"
        }

    return {
        "action": "ALERT_ONLY",
        "reason": "Anomaly detected, monitoring"
    }
