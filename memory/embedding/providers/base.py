from abc import ABC, abstractmethod


class BaseEmbeddingProvider(ABC):
    
    @abstractmethod
    def generate_embedding(self, text:str):
        """
        Generate a vector representation
        """
        pass

    @property
    @abstractmethod
    def model_name(self):
        pass
        