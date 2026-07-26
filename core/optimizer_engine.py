from optimization.memory_reader import get_similar_experience
from optimization.confidence_engine import memory_confidence
from optimization.resource_brain import ResourceBrain


class OptimizerEngine:

    def __init__(self):
        self.resource_brain = ResourceBrain()

    def decide(
        self,
        system_state,
        queue_size,
        current_capacity,
        event_rate,
        forecast
    ):

        state_vector = {
            "event_rate": event_rate,
            "queue_size": queue_size
        }

        # ⭐ Predictive proactive scaling

        if forecast == "SURGE_COMING":
            return "PREDICTIVE_SCALE_UP_STRONG", current_capacity + 40

        elif forecast == "LOAD_RISING" and queue_size > 40:
            return "PREDICTIVE_SCALE_UP_LIGHT", current_capacity + 20

        elif forecast == "LOAD_DROP" and queue_size < 20:
            return "PREDICTIVE_SCALE_DOWN", max(40, current_capacity - 15)

        # ⭐ Memory intelligence

        memory_action = get_similar_experience(state_vector)
        confidence = memory_confidence(state_vector)

        if memory_action and confidence > 0.6:

            if memory_action.startswith("MEMORY_"):
                return memory_action, current_capacity
            else:
                return f"MEMORY_{memory_action}", current_capacity

        # ⭐ Resource efficiency intelligence

        cost_state = self.resource_brain.evaluate_cost_pressure(
            current_capacity,
            queue_size
        )

        if cost_state == "OVER_PROVISIONED":
            return "RESOURCE_SCALE_DOWN", max(40, current_capacity - 20)

        elif cost_state == "UNDER_PROVISIONED":
            return "RESOURCE_SCALE_UP", current_capacity + 20

        # ⭐ Reactive stability scaling (last fallback)

        scale_action = "HOLD"
        new_capacity = current_capacity

        if system_state == "CRITICAL":
            scale_action = "SCALE_UP_STRONG"
            new_capacity = current_capacity + 40

        elif system_state == "UNSTABLE":
            scale_action = "SCALE_UP_LIGHT"
            new_capacity = current_capacity + 20

        elif system_state == "NORMAL" and queue_size < 30:
            scale_action = "SCALE_DOWN"
            new_capacity = max(40, current_capacity - 10)

        return scale_action, new_capacity