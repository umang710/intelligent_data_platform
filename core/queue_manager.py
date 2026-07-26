class QueueManager:
    def __init__(self, processing_capacity=80):
        self.queue_size = 0
        self.processing_capacity = processing_capacity

    def update_queue(self, incoming_events):
        """
        Simulates queue backlog dynamics.
        queue_next = queue_current + incoming - processed
        """

        processed = min(self.processing_capacity, self.queue_size + incoming_events)

        self.queue_size = max(
            self.queue_size + incoming_events - processed,
            0
        )

        return self.queue_size, processed

    def set_processing_capacity(self, new_capacity):
        self.processing_capacity = new_capacity