import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
import joblib
import os

from dataset_builder import load_telemetry
from preprocess import preprocess
from autoencoder import AutoEncoder

# Load dataset
df = load_telemetry()
X, scaler = preprocess(df)

# 🔥 SAVE SCALER (CRITICAL)
os.makedirs("ml/models", exist_ok=True)
joblib.dump(scaler, "ml/models/scaler.pkl")

# Prepare tensors
tensor_X = torch.tensor(X, dtype=torch.float32)
dataset = TensorDataset(tensor_X)
loader = DataLoader(dataset, batch_size=32, shuffle=True)

# Model
model = AutoEncoder(input_dim=X.shape[1])
criterion = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Train
EPOCHS = 20
for epoch in range(EPOCHS):
    epoch_loss = 0.0
    for batch in loader:
        optimizer.zero_grad()
        recon = model(batch[0])
        loss = criterion(recon, batch[0])
        loss.backward()
        optimizer.step()
        epoch_loss += loss.item()

    print(f"Epoch {epoch+1}/{EPOCHS} | Loss: {epoch_loss:.6f}")

# Save model
torch.save(model.state_dict(), "ml/models/autoencoder.pt")
print("[✓] Model & scaler saved successfully")
