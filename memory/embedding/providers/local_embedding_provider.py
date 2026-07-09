from sentence_transformers import SentenceTransformer
from .base import BaseEmbeddingProvider


class LocalEmbeddingProvider(BaseEmbeddingProvider):
    
    _model = None
    
    def __init__(self):
        # super().__init__()
        if LocalEmbeddingProvider._model is None:
            LocalEmbeddingProvider._model = SentenceTransformer(
                "sentence-transformers/all-MiniLM-L6-v2",
                local_files_only=True,
            )
            print("Loaded Successfully")
        
        self.model = LocalEmbeddingProvider._model
    
    @property
    def model_name(self):
        return "all-MiniLM-L6-v2"
    
    def generate_embedding(self, text):
        # return super().generate_embedding(text)
        return self.model.encode(text).tolist()