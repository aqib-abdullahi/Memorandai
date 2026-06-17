from django.shortcuts import get_object_or_404
from memory.models import Memory
from core.choices.memory import MemoryStatus


class MemoryRetrievalService:
    
    @classmethod
    def get_memory(cls, memory_id):
        
        return get_object_or_404(
            Memory.objects.exclude(
                status=MemoryStatus.DELETED
            ).select_related(
                "content_record",
                "namespace",
                "agent",
                "observation",
            ),
            id=memory_id
        )
    
    @classmethod
    def list_memories(
        cls,
        namespace_id=None,
        agent_id=None,
        memory_type=None,
        status=None,   
    ):
        queryset = Memory.objects.exclude(
            status=MemoryStatus.DELETED
        ).select_related(
            "content_record",
            "namespace",
            "agent",
            "observation",
        )
        
        if namespace_id:
            queryset = queryset.filter(
                namespace_id=namespace_id
            )
        
        if agent_id:
            queryset = queryset.filter(
                agent_id=agent_id
            )
        
        if memory_type:
            queryset = queryset.filter(
                memory_type=memory_type
            )

        if status:
            queryset = queryset.filter(
                status=status
            )
        
        return queryset.order_by(
            "-created_at"
        )

        