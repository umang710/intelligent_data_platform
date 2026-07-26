import random


class AnomalyEngine:
    def __init__(self, ema_alpha=0.3):
        self.ema_alpha = ema_alpha
        self.ema_score = -1.0

    def detect(
        self,
        utilization,
        backlog_pressure,
        stability_index
    ):
        """
        Calculates an anomaly score using Exponential Moving Average (EMA)
        to detect trend shifts more realistically than pure random noise.
        """

        raw_score = (
            0.5 * backlog_pressure +
            0.3 * stability_index +
            0.2 * utilization
        )

        if self.ema_score == -1.0:
            self.ema_score = raw_score
        else:
            self.ema_score = (self.ema_alpha * raw_score) + ((1 - self.ema_alpha) * self.ema_score)

        anomaly_score = self.ema_score

        if anomaly_score > 2.2:
            state = "CRITICAL"
        elif anomaly_score > 1.4:
            state = "UNSTABLE"
        else:
            state = "NORMAL"

        return anomaly_score, state