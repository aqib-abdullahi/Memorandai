from django.db import models
from core.models import BaseModel
from core.choices.source import SourceType, SourceStatus


class Source(BaseModel):
    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE
    )
    
    source_type = models.CharField(
        max_length=50,
        choices=SourceType.choices
    )
    
    external_id = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )
    
    title = models.CharField(
        max_length=255,
        null=True
        
    )
    
    description = models.TextField(
        blank=True
    )
    
    status = models.CharField(
        max_length=20,
        choices=SourceStatus.choices,
        default=SourceStatus.ACTIVE
    )
    
    metadata = models.JSONField(
        default=dict
    )
    
    class Meta:
        indexes = [
            models.Index(fields=["namespace"]),
            models.Index(fields=["source_type"]),
            models.Index(fields=["external_id"]),
        ]