
import streamlit as st
import pandas as pd
from utils import load_json
from streamlit_autorefresh import st_autorefresh
import time
st.query_params.update({"refresh": str(time.time())})

st_autorefresh(interval=5000, key="soc_refresh")  # refresh every 5 sec
st.set_page_config(page_title="ACIF SOC Dashboard", layout="wide")

st.title("🛡️ Autonomous Cyber Intelligence Fabric")
st.caption("Real-Time SOC Dashboard")

# Load data
telemetry_df = load_json("telemetry_by_node.json")
scores_df = load_json("realtime_scores.json")
response_df = load_json("response_log.json")

# =============================
# NODE OVERVIEW
# =============================
st.subheader("🖥️ Node Overview")

if not scores_df.empty:
    latest_nodes = scores_df["node_id"].unique().tolist()
    st.success(f"Active Nodes: {latest_nodes}")
else:
    st.error("Server is running, but no telemetry written yet.")


# =============================
# ANOMALY STATUS
# =============================
st.subheader("🚨 Anomaly Detection")

if not scores_df.empty:
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Events", len(scores_df))

    with col2:
        st.metric(
            "Anomalies",
            scores_df["is_anomaly"].sum()
        )

    with col3:
        st.metric(
            "Normal Events",
            (~scores_df["is_anomaly"]).sum()
        )
else:
    st.info("Waiting for real-time anomaly data…")

# =============================
# ANOMALY SCORE TREND
# =============================
st.subheader("📈 Anomaly Score Trend")

if not scores_df.empty:
    st.line_chart(
        scores_df["anomaly_score"].tail(50)
    )
else:
    st.info("Waiting for anomaly score data…")


# =============================
# RESPONSE ACTIONS
# =============================
st.subheader("🛑 Response Actions Log")

if not response_df.empty:
    st.dataframe(
        response_df.sort_values("timestamp", ascending=False)
    )
else:
    st.info("No response actions logged yet.")

# =============================
# RAW DATA (OPTIONAL)
# =============================
with st.expander("📄 View Raw Telemetry Data"):
    if not telemetry_df.empty:
        st.dataframe(telemetry_df)
    else:
        st.write("No telemetry data available.")
