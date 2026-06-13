from django.shortcuts import get_object_or_404
from memory.models import Memory


class MemoryRetrievalService:
    
    @classmethod
    def get_memory(cls, memory_id):
        
        return get_object_or_404(
            Memory.objects.select_related(
                "content_record",
                "namespace",
                "agent",
                "observation",
            ),
            id=memory_id
        )