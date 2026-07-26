class PredictiveBrain:

    def __init__(self):
        self.history = []

    def forecast_load(self, event_rate):

        self.history.append(event_rate)

        if len(self.history) > 6:
            self.history.pop(0)

        if len(self.history) < 3:
            return "UNKNOWN"

        trend = self.history[-1] - self.history[0]

        if trend > 60:
            return "SURGE_COMING"

        elif trend > 25:
            return "LOAD_RISING"

        elif trend < -40:
            return "LOAD_DROP"

        else:
            return "STABLE"