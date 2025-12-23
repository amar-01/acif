import sys
import os
import torch
import numpy as np
import joblib

# Add project root to path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from ml.autoencoder import AutoEncoder
from server.preprocess_rt import extract_features

# Load model
MODEL_PATH = os.path.join(PROJECT_ROOT, "ml", "models", "autoencoder.pt")
SCALER_PATH = os.path.join(PROJECT_ROOT, "ml", "models", "scaler.pkl")

model = AutoEncoder(input_dim=8)
model.load_state_dict(torch.load(MODEL_PATH, map_location="cpu"))
model.eval()

# 🔥 Load SAME scaler used during training
scaler = joblib.load(SCALER_PATH)

ERROR_HISTORY = []
WINDOW = 50

def infer_anomaly(telemetry: dict):
    # Extract raw features
    features = extract_features(telemetry).reshape(1, -1)

    # 🔥 SCALE FEATURES (CRITICAL FIX)
    features_scaled = scaler.transform(features)

    x = torch.tensor(features_scaled, dtype=torch.float32)

    with torch.no_grad():
        recon = model(x)
        mse = torch.mean((x - recon) ** 2).item()

    ERROR_HISTORY.append(mse)
    if len(ERROR_HISTORY) > WINDOW:
        ERROR_HISTORY.pop(0)

    threshold = float(np.mean(ERROR_HISTORY) + 2 * np.std(ERROR_HISTORY))

    return {
        "anomaly_score": float(mse),
        "threshold": threshold,
        "is_anomaly": bool(mse > threshold)
    }
