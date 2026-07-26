# Autonomous AI Control Plane 🚀

An intelligent, self-healing system simulator developed as a robust engineering blueprint for modern data platforms. This application autonomously manages queue capacities, detects anomalies, and auto-scales infrastructure by predicting and reacting to simulated traffic spikes in real time.

---

## Use Case Objective
*"Infrastructure should heal itself before it breaks."*

The core objective of this project is to bridge **Data Science** and **Site Reliability Engineering (SRE)**. Instead of relying on static scaling thresholds, this system utilizes machine learning to continuously monitor stream telemetry, predict imminent bottlenecks, and autonomously allocate or de-allocate compute capacity before system degradation occurs.

## Intelligent Architecture
This system is composed of two heavily decoupled, asynchronous components:

1. **The Intelligence Engine (`main.py`)**: A continuous background worker that simulates network traffic and evaluates it through a multi-layered AI pipeline:
   - **Workload Intelligence**: Classifies incoming traffic patterns (Normal, Spike, Low Load).
   - **Predictive Brain**: Forecasts upcoming load based on real-time event rates and historical states.
   - **Anomaly Engine**: Detects system degradation, high backlog pressure, and instability before critical failure.
   - **Optimizer Engine**: Decides whether to scale up/down processing capacity dynamically to maintain system equilibrium.
   - **Explainable AI (XAI) Brain**: Generates natural language insights explaining *why* the AI made a specific scaling decision.

2. **The Telemetry Dashboard (`dashboard/app.py`)**: A real-time visualization layer that reads the output of the intelligence engine and renders system metrics, queue sizes, and AI explanations on a clean, responsive UI.

## Key Features
* **Auto-Scaling Simulation:** Watch the system dynamically allocate processing capacity when a traffic spike hits and gracefully spin down when idle.
* **Explainable AI (XAI):** The system doesn't just act as a black box; it generates human-readable logs explaining the exact statistical thresholds and rationale behind its infrastructure changes.
* **Microservice Design:** The backend simulation and frontend visualization communicate strictly via state files, mirroring actual production microservice boundaries (allowing for future integration with actual Redis/Kafka queues).
* **Dockerized Orchestration:** Fully containerized with `docker-compose` to ensure exact environment reproducibility and seamless spin-up.

## 🛠️ Tech Stack
* **Core Logic:** `Python 3.x`, `Pandas`
* **Visualization:** `Streamlit`
* **Orchestration:** `Docker`, `Docker Compose`

## 🚀 How to Run Locally

Because this project relies on a background worker *and* a frontend web app running asynchronously, the easiest way to launch it is using Docker.

1. Clone the repository:
   ```bash
   git clone https://github.com/umang710/AI-Control-Plane.git
   cd AI-Control-Plane
   ```
2. Build and run using Docker Compose:
   ```bash
   docker-compose up --build
   ```
3. Open your browser and navigate to `http://localhost:8501` to view the live dashboard.

*(Alternatively, for local development without Docker, you can run `python main.py` in one terminal, and `streamlit run dashboard/app.py` in a second terminal).*
