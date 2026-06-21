from memory.embedding.providers.factory import (
    EmbeddingProviderFactory
)
from memory.retrieval.providers.pgvector_provider import (
    PgVectorRetrievalProvider
)


class EmbeddingRetrievalService:
    
    def search(
        self,
        query,
        limit=10
    ):
        embedding_provider = (
            EmbeddingProviderFactory.get_provider()
        )
        
        query_embedding = (
            embedding_provider.generate_embedding(query)
        )
        
        # retrieval
        retrieved = PgVectorRetrievalProvider().search(
            query_embedding=query_embedding,
            limit=limit
        )
        
        return retrieved