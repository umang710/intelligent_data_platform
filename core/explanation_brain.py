class ExplanationBrain:

    def explain(
        self,
        event_rate,
        queue_size,
        latency,
        system_state,
        forecast,
        action
    ):

        reasons = []

        # load reasoning
        if queue_size > 120:
            reasons.append("extreme backlog pressure detected")

        elif queue_size > 60:
            reasons.append("queue growth indicating processing lag")

        elif queue_size == 0:
            reasons.append("no backlog present in pipeline")

        # latency reasoning
        if latency > 5:
            reasons.append("high end-to-end latency observed")

        elif latency < 0.5:
            reasons.append("pipeline latency operating in optimal band")

        # predictive reasoning
        if forecast == "SURGE_COMING":
            reasons.append("predictive model forecasting incoming traffic spike")

        elif forecast == "LOAD_DROP":
            reasons.append("load forecast suggests reduced demand")

        # state reasoning
        if system_state == "CRITICAL":
            reasons.append("system stability index in critical zone")

        elif system_state == "UNSTABLE":
            reasons.append("load volatility detected by anomaly engine")

        # action summary
        decision = action.replace("_", " ").lower()

        explanation = (
            f"AI decided to **{decision}** because "
            + ", ".join(reasons[:3])
            + "."
        )

        return explanation