from django.db import models
from core.models import BaseModel
from knowledge_graph.choices.entity import EntityType as GraphEntityType


class Entity(BaseModel):

    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE,
        related_name="entities"
    )

    name = models.CharField(
        max_length=255
    )

    canonical_name = models.CharField(
        max_length=255,
        blank=True
    )

    entity_type = models.CharField(
        max_length=50,
        choices=GraphEntityType.choices,
        default=GraphEntityType.OTHER
    )

    metadata = models.JSONField(
        default=dict,
        blank=True
    )

    class Meta:

        indexes = [

            models.Index(
                fields=[
                    "namespace"
                ]
            ),

            models.Index(
                fields=[
                    "entity_type"
                ]
            ),

            models.Index(
                fields=[
                    "name"
                ]
            ),
        ]

        unique_together = (
            "namespace",
            "name",
            "entity_type"
        )

    def __str__(self):
        return (
            f"{self.name} "
            f"({self.entity_type})"
        )