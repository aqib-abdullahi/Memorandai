from abc import  ABC, abstractmethod


class BaseRetrievalProvider(ABC):
    
    @abstractmethod
    def search(
        self,
        query_embedding,
        limit=10
    ):
        pass