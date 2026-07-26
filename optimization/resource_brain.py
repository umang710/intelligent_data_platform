class ResourceBrain:

    def evaluate_cost_pressure(
        self,
        current_capacity,
        queue_size
    ):

        if queue_size == 0 and current_capacity > 80:
            return "OVER_PROVISIONED"

        elif queue_size > 20:
            return "UNDER_PROVISIONED"

        else:
            return "OPTIMAL"