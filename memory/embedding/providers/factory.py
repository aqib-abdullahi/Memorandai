from django.conf import settings
from .local_embedding_provider import LocalEmbeddingProvider


class EmbeddingProviderFactory:
    
    @staticmethod
    def get_provider():
        # return LocalEmbeddingProvider()
        provider = getattr(
            settings,
            "EMBEDDING_PROVIDER",
            "local"
        )
        
        if provider == "local":
            return LocalEmbeddingProvider()
        
        raise ValueError(
            f"Unsupported embedding provider: {provider}"
        )