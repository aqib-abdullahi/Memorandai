from django.db import models
from core.models import BaseModel


class Namespace(BaseModel):
    
    name = models.CharField(
        max_length=255
    )
    slug = models.SlugField(
        unique=True
    )
    description = models.TextField(
        blank=True
    )
    is_active = models.BooleanField(
        default=True
    )
    
    def __str__(self):
        return self.name
    
    class Meta:
        indexes = [
            models.Index(fields=["slug"]),
            models.Index(fields=["is_active"]),
        ]