from django.db import models

from core.models import BaseModel


class MemoryEntity(BaseModel):

    memory = models.ForeignKey(
        "memory.Memory",
        on_delete=models.CASCADE,
        related_name="memory_entities"
    )

    entity = models.ForeignKey(
        "knowledge_graph.Entity",
        on_delete=models.CASCADE,
        related_name="memory_entities"
    )

    confidence_score = models.FloatField(
        default=1.0
    )

    metadata = models.JSONField(
        default=dict,
        blank=True
    )

    class Meta:

        indexes = [

            models.Index(
                fields=[
                    "memory"
                ]
            ),

            models.Index(
                fields=[
                    "entity"
                ]
            ),
        ]

        unique_together = (
            "memory",
            "entity"
        )

    def __str__(self):
        return (
            f"{self.memory_id} -> "
            f"{self.entity.name}"
        )