from django.db import models

class EventType(models.TextChoices):
    
    OBSERVATION_CREATED = (
        "observation_created",
        "Observation Created"
    )
    
    MEMORY_CREATED = (
        "memory_created",
        "Memory Created"
    )
    
    MEMORY_ARCHIVED = (
        "memory_archived",
        "Memory Archived"
    )

    MEMORY_DELETED = (
        "memory_deleted",
        "Memory Deleted"
    )
    
    MEMORY_UPDATED = (
        "memory_updated",
        "Memory Updated"
    )

class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        RUNNING = "running", "Running"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"
    
class ProcessingStage(models.TextChoices):
    RECEIVED = "received", "Received"
    MEMORY_CREATED = "memory_created", "Memory Created"
    EMBEDDED = "embedded", "Embedded"
    ENTITY_RESOLVED = "entity_resolved", "Entity Resolved"
    RELATIONSHIPS_CREATED = "relationships_created", "Relationships Created"
    COMPLETED = "completed", "Completed"