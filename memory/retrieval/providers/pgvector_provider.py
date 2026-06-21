from pgvector.django import CosineDistance
from memory.models import MemoryContent


class PgVectorRetrievalProvider:
    
    def search(
        self,
        query_embedding,
        limit=10
    ):
        return (
            MemoryContent.objects.exclude(
                embedding_vector__isnull=True
            ).annotate(
                distance=CosineDistance(
                    "embedding_vector",
                    query_embedding
                )
            ).order_by("distance")[:limit]
        )