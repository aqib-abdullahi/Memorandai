from django.db import models
# from core.choices.event import Status, ProcessingStage
from core.choices.observation import ProcessingStage, ObservationStatus
from core.models import BaseModel
from core.choices.entity import EntityType as EventEntityType


class Event(BaseModel):
    event_type = models.CharField(
        max_length=100,
        db_index=True
    )
    
    entity_type = models.CharField(
        max_length=100,
        db_index=True,
        default="memory",
        choices=EventEntityType.choices
    )
    
    entity_id = models.CharField(
        max_length=26,
        db_index=True
    )
    
    payload = models.JSONField(
        default=dict,
        blank=True
    )
    
    status = models.CharField(
        max_length=20,
        default="pending",
        db_index=True
    )
    
    class Meta:
       ordering = ["-created_at"]
       indexes = [
           models.Index(
               fields=["event_type"]
           ),
           models.Index(
               fields=["entity_type", "entity_id"]
           ),
           models.Index(
               fields=["status"]
           ),
       ]
       
    def __str__(self):
        return (
            f"{self.event_type} - "
            f"{self.entity_type}"
        )

# class EventType(models.TextChoices):
    
#     OBSERVATION_CREATED = (
#         "observation_created",
#         "Observation Created"
#     )
    
#     MEMORY_CREATED = (
#         "memory_created",
#         "Memory Created"
#     )

class ProcessingLog(BaseModel):


    observation = models.ForeignKey(
        "observations.Observation",
        on_delete=models.CASCADE,
        related_name="processing_logs",
    )

    stage = models.CharField(
        max_length=100,
        choices=ProcessingStage.choices,
    )

    status = models.CharField(
        max_length=20,
        choices=ObservationStatus.choices,
        default=ObservationStatus.PENDING,
        db_index=True,
    )

    started_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    duration_ms = models.PositiveIntegerField(
        null=True,
        blank=True,
    )

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["observation", "stage"]
            ),
            models.Index(
                fields=["status"]
            ),
            models.Index(
                fields=["created_at"]
            ),
        ]

    def __str__(self):
        return (
            f"{self.observation_id} - "
            f"{self.stage} ({self.status})"
        )

class FailureLog(BaseModel):
    observation = models.ForeignKey(
        "observations.Observation",
        on_delete=models.CASCADE,
        related_name="failure_logs",
    )

    stage = models.CharField(
        max_length=100,
        db_index=True,
    )

    error_type = models.CharField(
        max_length=255,
        blank=True,
    )

    error_message = models.TextField()

    traceback = models.TextField(
        blank=True,
    )

    metadata = models.JSONField(
        default=dict,
        blank=True,
    )

    is_resolved = models.BooleanField(
        default=False,
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(
                fields=["observation"]
            ),
            models.Index(
                fields=["stage"]
            ),
            models.Index(
                fields=["is_resolved"]
            ),
            models.Index(
                fields=["created_at"]
            ),
        ]

    def __str__(self):
        return (
            f"{self.stage} - "
            f"{self.error_type}"
        )