from django.db import models
from core.models import BaseModel
from core.validators.score_validator import validate_score
from .managers import ActiveMemoryManager
from core.choices.memory import MemoryStatus, MemoryType


class Memory(BaseModel):
    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE
    )
    
    agent = models.ForeignKey(
        "agents.Agent",
        on_delete=models.CASCADE
    )
    
    observation = models.ForeignKey(
        "observations.Observation",
        on_delete=models.CASCADE,
        related_name="memory"
    )
    
    memory_type = models.CharField(
        max_length=50,
        default=MemoryType.WORKING,
        choices=MemoryType.choices
    )
    
    status = models.CharField(
        max_length=20,
        default=MemoryStatus.ACTIVE,
        choices=MemoryStatus.choices
    )
    
    importance_score = models.FloatField(
        default=0.5,
        validators=[validate_score]
    )
    confidence_score = models.FloatField(
        default=0.5,
        validators=[validate_score]
    )
    
    version = models.IntegerField(
        default=1
    )
    
    objects = models.Manager()
    active = ActiveMemoryManager()
    
    class Meta:
        indexes = [

            models.Index(
                fields=["namespace"]
            ),

            models.Index(
                fields=["agent"]
            ),

            models.Index(
                fields=["memory_type"]
            ),

            models.Index(
                fields=["status"]
            ),

            models.Index(
                fields=["created_at"]
            ),
        ]

from pgvector.django import VectorField

class MemoryContent(BaseModel):
    memory = models.OneToOneField(
        Memory,
        on_delete=models.CASCADE,
        related_name="content_record"
    )
    
    content = models.TextField()
    
    summary = models.TextField(
        blank=True,
        null=True
    )
    
    embedding = models.JSONField(
        null=True,
        blank=True
    )
    
    embedding_vector = VectorField(
        dimensions=384,
        null=True,
        blank=True
    )
    
    embedding_model = models.CharField(
        max_length=100,
        blank=True
    )
    
    embedding_version = models.CharField(
        max_length=50,
        blank=True
    )