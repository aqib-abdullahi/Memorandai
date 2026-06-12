from django.db import models
from core.models import BaseModel


class Agent(BaseModel):
    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE,
        related_name="agents"
    )
    name = models,models.CharField(
        max_length=255
    )
    slug = models.SlugField()
    description = models.TextField(
        blank=True
    )
    is_active = models.BooleanField(
        default=True
    )
    
    class Meta:
        unique_together = (
            "namespace",
            "slug"
        )