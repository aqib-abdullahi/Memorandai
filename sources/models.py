from django.db import models
from core.models import BaseModel


class Source(BaseModel):
    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE
    )
    
    source_type = models.CharField(
        max_length=50
    )
    
    external_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    
    title = models,models.CharField(
        max_length=255
    )
    
    metadata = models.JSONField(
        default=dict
    )