
# Intelligent Anomaly Detection Network (IADN)

## 📌 Overview
Intelligent Anomaly Detection Network (IADN) is an end‑to‑end, AI‑driven cybersecurity system designed to continuously monitor system and network behavior, detect anomalies using deep learning, provide explainable insights, and support semi‑autonomous response actions through a centralized Security Operations Center (SOC) dashboard.

The system overcomes the limitations of traditional signature‑based security tools by learning normal system behavior and identifying unknown or zero‑day anomalies in real time.

## 🎯 Key Objectives
- **Continuous OS‑level and network telemetry monitoring**
- **Real‑time anomaly detection** using deep learning
- **Explainable AI decisions** (human‑readable reasons)
- **Semi‑autonomous, safe response actions**
- **Centralized SOC‑style visualization dashboard**
- **Modular, scalable, and secure architecture**

## 🧠 System Architecture (High Level)

Endpoint Agents
↓
Encrypted Communication
↓
Central Intelligence Server
↓
AI Anomaly Detection Engine
↓
Decision & Explainability Engine
↓
SOC Dashboard (Visualization)





## 🧩 Core Components

### 1️⃣ Endpoint Agent
- Collects OS and network telemetry
- Encrypts and transmits data
- Runs continuously as a monitoring daemon

**Collected Metrics:**
- CPU usage
- Memory usage
- Disk usage
- Process count
- Network bytes & packets
- Timestamp

### 2️⃣ Secure Communication Layer
- Encrypted data‑in‑transit
- Pre‑shared symmetric keys
- Lightweight HTTP‑based communication

### 3️⃣ Central Server
- Receives encrypted telemetry
- Decrypts and validates payloads
- Manages node identities
- Aggregates telemetry data
- Triggers AI inference

### 4️⃣ AI Anomaly Detection Engine
- **Model:** Deep Autoencoder (PyTorch)
- **Training:** Offline on normal behavior
- **Inference:** Real‑time reconstruction error
- **Thresholding:** Adaptive (sliding window)

**Why Autoencoder?**
- No labeled attack data required
- Effective for zero‑day anomaly detection

### 5️⃣ Explainability Engine
- Converts AI outputs into human‑readable reasons
- Example explanations:
  - High CPU usage
  - Abnormal outbound traffic
  - Unusual process count

### 6️⃣ Decision Engine
- Semi‑autonomous response logic
- **Actions:**
  - NONE
  - ALERT_ONLY
  - KILL_PROCESS
- All actions are logged for auditability

### 7️⃣ SOC Dashboard
- Real‑time visualization (Streamlit)
- **Displays:**
  - Active nodes
  - Anomaly counts
  - Anomaly score trends
  - Response actions
  - Attack timeline

## 📁 Project Directory Structure

# ACIF Project Structure

acif
│
├─ agent
│  │
│  ├─ agent_runner.py
│  ├─ collector.py
│  ├─ encryptor.py
│  └─ sender.py
│
├─ server
│  │
│  ├─ receiver.py
│  ├─ ai_inference.py
│  ├─ decision_engine.py
│  ├─ explainability.py
│  ├─ decryptor.py
│  ├─ aggregator.py
│  ├─ node_registry.py
│  └─ storage
│
├─ ml
│  │
│  ├─ train_autoencoder.py
│  ├─ autoencoder.py
│  ├─ preprocess.py
│  └─ models
│
├─ dashboard
│  │
│  ├─ app.py
│  └─ utils.py
│
├─ start_server.bat
├─ start_agent.bat
├─ start_dashboard.bat
├─ stop_all.bat
├─ requirements.txt
└─ README.md


## ⚙️ Installation & Setup

### 🔧 Prerequisites
- Python 3.10 or higher
- Windows / Linux
- Minimum 8 GB RAM recommended

### 📦 Install Dependencies
```bash
pip install -r requirements.txt

▶️ How to Run the System (Demo‑Ready)
1️⃣ Start Central Server

start_server.bat
2️⃣ Start Endpoint Agent
bash
start_agent.bat
3️⃣ Start SOC Dashboard
bash
start_dashboard.bat
🌐 Dashboard Access
Open your browser and navigate to:

text
http://localhost:8501
🧪 Typical User Flow
Admin installs server and agents

Agents start sending telemetry

AI engine detects anomalies

Dashboard visualizes alerts

Decision engine suggests response

Analyst reviews explanation & timeline

📊 Output Artifacts
The system generates the following runtime files:

telemetry_by_node.json – Aggregated telemetry

realtime_scores.json – Anomaly detection results

response_log.json – Response actions

attack_timeline.json – Chronological attack view

🔐 Security Features
Encrypted telemetry transmission

No raw sensitive data stored

Read‑only SOC dashboard

Semi‑autonomous response model

⚠️ System Limitations
User‑space monitoring only
Single‑machine evaluation
Rule‑based explainability
No kernel‑level hooks

(These are intentional academic design choices.)

🚀 Future Enhancements
Federated learning across nodes

Graph‑based attack correlation

Kernel‑level telemetry (eBPF)

SHAP‑based explainability

Cloud‑scale deployment

🎓 Academic Information
Project Type: Final Year B.Tech (CSE)

Domain: Cybersecurity + Artificial Intelligence
