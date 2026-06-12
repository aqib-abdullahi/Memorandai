from django.db import models


class ObservationStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    PROCESSING = "processing", "Processing"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"

class ProcessingStage(models.TextChoices):
    RECEIVED = "received", "Received"
    MEMORY_CREATED = "memory_created", "Memory Created"
    COMPLETED = "completed", "Completed"