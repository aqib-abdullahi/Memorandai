from django.db import models

from core.models import BaseModel


class EntityRelationship(BaseModel):

    memory = models.ForeignKey(
        "memory.Memory",
        on_delete=models.CASCADE,
        related_name="entity_relationships",
        null=True,
        blank=True,
    )
    
    source_entity = models.ForeignKey(
        "knowledge_graph.Entity",
        on_delete=models.CASCADE,
        related_name="outgoing_relationships"
    )

    relationship = models.ForeignKey(
        "knowledge_graph.Relationship",
        on_delete=models.CASCADE
    )

    target_entity = models.ForeignKey(
        "knowledge_graph.Entity",
        on_delete=models.CASCADE,
        related_name="incoming_relationships"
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
                    "source_entity"
                ]
            ),

            models.Index(
                fields=[
                    "target_entity"
                ]
            ),
        ]

        unique_together = (
            "source_entity",
            "relationship",
            "target_entity"
        )