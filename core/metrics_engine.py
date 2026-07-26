class MetricsEngine:

    def compute_metrics(
        self,
        event_rate,
        throughput,
        queue_size,
        latency
    ):
        """
        Converts raw system behaviour into structured features.
        These are ML-ready signals.
        """

        utilization = throughput / (event_rate + 1)

        backlog_pressure = queue_size / (throughput + 1)

        stability_index = latency * backlog_pressure

        risk_score = (
            0.4 * utilization +
            0.4 * backlog_pressure +
            0.2 * stability_index
        )

        if risk_score < 0.8:
            risk_level = "LOW"
        elif risk_score < 1.5:
            risk_level = "MEDIUM"
        else:
            risk_level = "HIGH"

        return {
            "utilization": utilization,
            "backlog_pressure": backlog_pressure,
            "stability_index": stability_index,
            "risk_score": risk_score,
            "risk_level": risk_level
        }