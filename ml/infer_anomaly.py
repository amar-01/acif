import torch
import numpy as np
import pandas as pd

from autoencoder import AutoEncoder
from dataset_builder import load_telemetry
from preprocess import preprocess

# Load telemetry
df = load_telemetry()

# Preprocess
X, _ = preprocess(df)

# Load trained model
model = AutoEncoder(input_dim=X.shape[1])
model.load_state_dict(torch.load("ml/models/autoencoder.pt", map_location="cpu"))
model.eval()

# Convert to tensor
X_tensor = torch.tensor(X, dtype=torch.float32)

# Inference
with torch.no_grad():
    reconstructed = model(X_tensor)
    mse_tensor = torch.mean((X_tensor - reconstructed) ** 2, dim=1)

# ✅ Convert EVERYTHING to NumPy
mse = mse_tensor.numpy()

# Statistical threshold (mean + 2 std)
threshold = mse.mean() + 2 * mse.std()

# Attach results to DataFrame
df["anomaly_score"] = mse
df["is_anomaly"] = df["anomaly_score"] > threshold

# Output
print("\n--- Anomaly Detection Results (Last 10) ---")
print(df[["node_id", "anomaly_score", "is_anomaly"]].tail(10))
print(f"\nThreshold used: {threshold:.6f}")
