# Autonomous AI Control Plane: System Architecture

## 1. High-Level Overview (For Laymen)
Imagine you manage a giant toll booth on a busy highway. Normally, you have to watch the traffic, and if a massive traffic jam starts forming, you manually run out and open more toll lanes. 

This project is an **AI Manager** for that toll booth. 
- It watches the traffic (Event Stream).
- It predicts when a traffic jam is *about to happen* (Predictive Brain).
- It automatically opens and closes lanes to maintain a perfectly smooth flow while keeping costs low (Auto-Scaling Optimizer).
- Best of all, it explains *why* it made those decisions in plain English (Explainable AI).

In the software world, this is called **Site Reliability Engineering (SRE)**. We are using Machine Learning to automatically scale cloud infrastructure based on real-time network traffic.

---

## 2. System Orchestration

The system is built as a **Cloud-Native Microservices Architecture**, orchestrated entirely by **Docker Compose**. 

It runs 3 distinct "containers" (mini-computers) that talk to each other in real-time:

```mermaid
graph TD
    subgraph Container 1: Simulator (Backend)
        A[main.py] --> B(Predictive Brain)
        A --> C(Anomaly Engine)
        A --> D(Optimizer Engine)
        A --> E(Explanation Brain)
    end
    
    subgraph Container 2: Redis (Cache)
        F[(Redis In-Memory State)]
    end
    
    subgraph Container 3: Dashboard (Frontend)
        G[app.py Streamlit UI]
    end

    A -- "Writes Real-Time State (JSON)" --> F
    F -- "Reads Real-Time State" --> G
```

---

## 3. Component Breakdown

### A. The Simulator (`main.py`)
This is the core background worker. It loops continuously (every 1 second) and does the following:
1. **Generates Synthetic Traffic:** It randomly generates periods of Low Load, Normal Load, High Load, and massive Traffic Spikes.
2. **Runs the AI Engines:** It passes this traffic data through several AI modules to determine if the system is stable.
3. **Writes State:** It packages all the metrics, queue sizes, and AI decisions into a JSON object and pushes it to the Redis Cache.

### B. The AI Engines (Inside the Simulator)
- **Workload Intelligence:** Classifies the current traffic pattern (e.g., is this a normal day, or a sudden viral traffic spike?).
- **Predictive Brain:** Looks at the current event rate and predicts what the traffic will look like in the near future.
- **Anomaly Engine:** Calculates a mathematical "Threat Score" and "Operational Health Status" based on latency and queue backlogs.
- **Optimizer Engine:** The actual decision-maker. It decides whether to add processing capacity (scale up) or remove capacity to save money (scale down).
- **Explanation Brain (XAI):** Generates human-readable text explaining exactly *why* the Optimizer made its decision.

### C. The Redis Cache
Because the Simulator and the Dashboard are separate containers, they cannot easily share files. **Redis** acts as an ultra-fast, in-memory database bridging the two. The Simulator writes the system's "State" to Redis, and the Dashboard reads it.

### D. The Dashboard (`dashboard/app.py`)
Built with **Streamlit**, this is the frontend user interface. It pulls the latest state from Redis every 1.2 seconds and updates the visual metrics, line charts, and AI explanations live on the screen without the user having to refresh the page.

---

## 4. Tech Stack
- **Python 3.x:** Core programming language.
- **Streamlit:** Rapid UI framework for the frontend dashboard.
- **Pandas:** Data structures for metric evaluation.
- **Redis:** High-performance, in-memory key/value store for inter-process communication.
- **SQLite:** Stores historical telemetry data for the AI's learning memory.
- **Docker & Docker Compose:** Containerization and orchestration to ensure the app runs flawlessly on any cloud provider (Render, Railway, AWS).
