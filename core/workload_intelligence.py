class WorkloadIntelligence:

    def __init__(self):
        self.prev_event = None
        self.prev_queue = None

    def classify(self, event_rate, queue_size):

        pattern = "STEADY"

        if self.prev_event is not None:

            event_jump = event_rate - self.prev_event
            queue_jump = queue_size - self.prev_queue

            if event_jump > 80:
                pattern = "SPIKE"

            elif event_jump > 30:
                pattern = "BURST"

            if queue_size > 120:
                pattern = "OVERLOAD"

        self.prev_event = event_rate
        self.prev_queue = queue_size

        return pattern