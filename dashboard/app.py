import sys
import os
import streamlit as st
import time

# Force Python to look in the root directory for modules
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from core.system_state import read_state

st.set_page_config(
    page_title="Self-Optimizing AI Data Platform",
    layout="wide"
)

st.title("Self-Optimizing Real-Time Data Platform")

# ---------------- STATIC LAYOUT ----------------

metric_col1, metric_col2, metric_col3 = st.columns(3)

m1 = metric_col1.empty()
metric_col1.caption("Events arriving per second")
metric_col1.write("")
m2 = metric_col1.empty()
metric_col1.caption("Delayed items in backlog")

m3 = metric_col2.empty()
metric_col2.caption("Active processing capacity")
metric_col2.write("")
m4 = metric_col2.empty()
metric_col2.caption("Processing lag (measured in sec)")

m5 = metric_col3.empty()
metric_col3.caption("Mathematical threat score")
metric_col3.write("")
m6 = metric_col3.empty()
metric_col3.caption("Operational health status")

forecast_box = st.empty()
status_banner = st.empty()
brain_box = st.empty()
explanation_box = st.empty()
efficiency_box = st.empty()
confidence_box = st.empty()

st.markdown("### Real-Time Pipeline Flow")

flow_cols = st.columns(5)

flow_cols[0].markdown(
"""
🟦 **Ingestion**

Event Stream  
Kafka Simulation  
"""
)

flow_cols[1].markdown(
"""
🟨 **Queue Buffer**

Load absorption  
Backpressure control
"""
)

flow_cols[2].markdown(
"""
🟧 **AI Decision Engine**

Anomaly Detection  
Predictive Brain  
Memory Learning
"""
)

flow_cols[3].markdown(
"""
🟩 **Optimization Layer**

Auto Scaling  
Cost Optimization  
Throughput tuning
"""
)

flow_cols[4].markdown(
"""
🟪 **Serving Layer**

Dashboard  
Insights  
System State
"""
)

st.markdown("### AI System Architecture")

st.info(
"""
This platform simulates a **self-optimizing real-time data processing system**.

• Event streams are dynamically generated to mimic real production workloads  
• Queue intelligence models backlog pressure and ingestion saturation  
• Anomaly engine evaluates system stability using utilization & latency signals  
• Predictive brain forecasts upcoming workload surges  
• Memory intelligence learns from historical scaling efficiency  
• Optimization engine performs proactive scaling & cost-aware tuning  

The system continuously adapts throughput capacity in real-time  
to maintain stability, performance and resource efficiency.
"""
)

st.markdown("### System Performance Trend")

trend_chart = st.empty()

history_box = st.empty()

history = []
trend_data = []

REFRESH = 1.2

# ---------------- LIVE LOOP ----------------

while True:

    data = read_state()

    if data:

        # ----- metrics -----
        m1.metric("Event Rate", data["event_rate"])
        m2.metric("Queue Size", data["queue_size"])

        m3.metric("Throughput", data["throughput"])
        m4.metric("Latency", round(data["latency"], 2))

        m5.metric("Risk Level", data["risk_level"])
        m6.metric("System State", data["system_state"])

        # ----- forecast -----
        forecast_box.markdown("### 🔮 AI Forecast")
        forecast_box.info(data.get("forecast", "Analyzing trend..."))

        # ----- status banner -----
        status = data["system_state"]
        action = data["action"]

        if status == "CRITICAL":
            status_banner.error("AI STATUS: Heavy stress detected — aggressive scaling")

        elif status == "UNSTABLE":
            status_banner.warning("AI STATUS: Load volatility detected — stabilizing")

        elif "RESOURCE" in action:
            status_banner.info("AI STATUS: Infrastructure cost optimization active")

        elif "PREDICTIVE" in action:
            status_banner.success("AI STATUS: Predictive scaling engaged")

        else:
            status_banner.success("AI STATUS: System stable")

        # ----- brain source -----
        if "PREDICTIVE" in action:
            brain = "Predictive Intelligence Engine"
        elif "MEMORY" in action:
            brain = "Learning Memory Engine"
        elif "RESOURCE" in action:
            brain = "Resource Efficiency Engine"
        else:
            brain = "Reactive Stability Controller"

        brain_box.markdown("### 🧠 Decision Engine")
        brain_box.success(brain)

        # ----- explanation -----
        explanation_box.markdown("### 🤖 AI Decision Narrative")
        explanation_box.info(
            data.get(
                "explanation",
                "AI is continuously analysing workload patterns, queue pressure and latency signals."
            )
        )

        # ----- efficiency score -----
        efficiency_score = max(
            0,
            min(
                100,
                int(
                    (data["throughput"] * 0.5)
                    - (data["latency"] * 5)
                    - (data["queue_size"] * 0.2)
                )
            )
        )

        efficiency_box.markdown("### ⚡ System Efficiency")
        efficiency_box.metric("Score", f"{efficiency_score} / 100")

        # ----- confidence -----
        confidence = max(
            0,
            min(
                100,
                int(
                    100
                    - (data["queue_size"] * 0.4)
                    - (data["latency"] * 8)
                )
            )
        )

        confidence_box.markdown("### 🎯 AI Decision Confidence")
        confidence_box.metric("Confidence", f"{confidence} %")

        # ----- trend graph -----
        trend_data.append({
            "queue": data["queue_size"],
            "throughput": data["throughput"],
            "latency": data["latency"]
        })

        trend_data[:] = trend_data[-25:]

        trend_chart.line_chart(
            {
                "Queue": [x["queue"] for x in trend_data],
                "Throughput": [x["throughput"] for x in trend_data],
                "Latency": [x["latency"] for x in trend_data]
            },
            height=220
        )

        # ----- history -----
        history.append({
            "ER": data["event_rate"],
            "Q": data["queue_size"],
            "TP": data["throughput"],
            "Pattern": data["workload_pattern"],
            "Action": data["action"]
        })

        history[:] = history[-8:]

        history_box.markdown("### 📜 Recent Decisions")
        history_box.dataframe(history, width="stretch")

    time.sleep(REFRESH)