from django.db import models
from core.choices.memory import MemoryStatus

class ActiveMemoryManager(models.Manager):
    
    def get_queryset(self):
        
        return super().get_queryset().filter(
            status=MemoryStatus.ACTIVE
        )