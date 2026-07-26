import random
import time

from core.queue_manager import QueueManager
from core.metrics_engine import MetricsEngine
from core.anomaly_engine import AnomalyEngine
from core.optimizer_engine import OptimizerEngine
from core.system_state import write_state

from optimization.memory_store import initialize_memory, store_experience
from core.workload_intelligence import WorkloadIntelligence
from core.predictive_brain import PredictiveBrain
from core.explanation_brain import ExplanationBrain


queue_manager = QueueManager(processing_capacity=1)
metrics_engine = MetricsEngine()
anomaly_engine = AnomalyEngine()
optimizer = OptimizerEngine()

initialize_memory()

workload_engine = WorkloadIntelligence()
predictive_brain = PredictiveBrain()
explanation_brain = ExplanationBrain()

def generate_event_rate():

    mode = random.random()

    if mode < 0.25:
        return random.randint(20, 40)   # low load
    elif mode < 0.5:
        return random.randint(40, 80)   # normal load
    elif mode < 0.8:
        return random.randint(80, 120)  # high load
    else:
        return random.randint(150, 220) # spike


while True:

    event_rate = generate_event_rate()

    queue_size, processed = queue_manager.update_queue(event_rate)

    latency = queue_size * 0.05 + random.uniform(0.1, 0.5)
    throughput = processed

    # ⭐ NEW — workload intelligence
    workload_pattern = workload_engine.classify(
        event_rate,
        queue_size
    )

    forecast = predictive_brain.forecast_load(event_rate)

    metrics = metrics_engine.compute_metrics(
        event_rate,
        throughput,
        queue_size,
        latency
    )

    score, system_state = anomaly_engine.detect(
        metrics["utilization"],
        metrics["backlog_pressure"],
        metrics["stability_index"]
    )

    action, new_capacity = optimizer.decide(
        system_state,
        queue_size,
        queue_manager.processing_capacity,
        event_rate,
        forecast
    )

    queue_manager.set_processing_capacity(new_capacity)

    print(
        f"ER={event_rate} | Q={queue_size} | TP={throughput} | "
        f"LAT={round(latency,2)} | "
        f"PATTERN={workload_pattern} | "
        f"RISK={metrics['risk_level']} | "
        f"STATE={system_state} | "
        f"ACTION={action}"
    )

    explanation = explanation_brain.explain(
    event_rate,
    queue_size,
    latency,
    system_state,
    forecast,
    action
)

    state_data = {
        "event_rate": event_rate,
        "queue_size": queue_size,
        "throughput": throughput,
        "latency": latency,
        "risk_level": metrics["risk_level"],
        "system_state": system_state,
        "workload_pattern": workload_pattern,   # ⭐ NEW
        "forecast": forecast,
        "explanation": explanation,
        "action": action
    }

    store_experience(state_data)
    write_state(state_data)

    time.sleep(1)