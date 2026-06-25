from django.db import models

from core.models import BaseModel

from core.choices.relationship import (
    RelationshipType
)


class Relationship(BaseModel):

    name = models.CharField(
        max_length=100,
        choices=RelationshipType.choices,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    is_symmetric = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.name