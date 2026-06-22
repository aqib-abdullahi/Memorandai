from pgvector.django import CosineDistance
from memory.models import MemoryContent


class PgVectorRetrievalProvider:
    
    def search(
        self,
        query_embedding,
        namespace_id,
        agent_id=None,
        limit=10
    ):
        
        SIMILARITY_THRESHOLD = 0.6
        
        queryset = (
            MemoryContent.objects.filter(
                memory__namespace_id=namespace_id   
            )
        )
        
        if agent_id:
            queryset = queryset.filter(
                memory__agent_id=agent_id
            )
        
        queryset = (
            queryset.exclude(   
                embedding_vector__isnull=True
            ).annotate(
                distance=CosineDistance(
                    "embedding_vector",
                    query_embedding
                )
            ).filter(
                distance__lt=SIMILARITY_THRESHOLD
            ).order_by("distance")[:limit]
        )
        
        results = []
        
        for memory in queryset:
            results.append({
                "memory_id": str(memory.memory.id),
                "content": memory.content,
                "distance": float(memory.distance),
            })
        
        return results