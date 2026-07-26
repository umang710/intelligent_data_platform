# Autonomous AI Control Plane 🚀

🟢 **Live Demo:** [https://autonomous-ai-control-plane.up.railway.app/](https://autonomous-ai-control-plane.up.railway.app/)

An intelligent, self-healing system simulator that uses predictive algorithms and AI to autonomously manage queue capacities, detect anomalies, and auto-scale infrastructure based on simulated traffic spikes. 

This project bridges **Data Science** and **Site Reliability Engineering (SRE)**, demonstrating how machine learning can be used to manage cloud infrastructure and application backlogs.

## 🧠 System Architecture

The project is split into two asynchronous components that communicate via state files:

1. **The Intelligence Engine (`main.py`)**: A continuous background worker that simulates network traffic and runs it through multiple AI modules:
   - **Workload Intelligence**: Classifies traffic patterns (Normal, Spike, Low Load).
   - **Predictive Brain**: Forecasts upcoming load based on current event rates.
   - **Anomaly Engine**: Detects system degradation, high backlog pressure, and instability.
   - **Optimizer Engine**: Decides whether to scale up/down processing capacity dynamically.
   - **Explanation Brain**: Generates natural language insights explaining *why* the AI made a specific scaling decision.

2. **The Dashboard (`dashboard/app.py`)**: A real-time Streamlit visualization layer that reads the output of the intelligence engine and renders metrics, queue sizes, and AI explanations on a clean UI.

## 🛠️ Tech Stack
- **Python 3.x**
- **Streamlit** (Real-time data visualization)
- **Pandas** (Data structures)
- **Docker & Docker Compose** (Containerization & Orchestration)

## 🚀 How to Run Locally

Because this project relies on a background worker *and* a frontend web app, the easiest way to run it is using Docker.

1. Clone the repository
2. Run using Docker Compose:
   ```bash
   docker-compose up --build
   ```
3. Open your browser and navigate to `http://localhost:8501` to view the live dashboard.

*(Alternatively, you can run `python main.py` in one terminal, and `streamlit run dashboard/app.py` in a second terminal).*

## 💡 Key Features
- **Auto-Scaling Simulation**: Watch the system dynamically allocate processing capacity when a traffic spike hits.
- **Explainable AI (XAI)**: The system doesn't just scale; it generates human-readable logs explaining the exact threshold and rationale behind its infrastructure changes.
- **Microservice Design**: The backend simulation and frontend visualization are decoupled, allowing for future integration with actual Redis/Kafka queues.
