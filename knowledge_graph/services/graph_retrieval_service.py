from memory.models import Memory

from memory.retrieval.services.embedding_retrieval_service import (
    EmbeddingRetrievalService,
)

from knowledge_graph.services.graph_traversal_service import (
    GraphTraversalService,
)


class GraphRetrievalService:

    def __init__(self):

        self.embedding = EmbeddingRetrievalService()

        self.graph = GraphTraversalService()

    def retrieve(
        self,
        query,
        namespace_id,
        agent_id=None,
        limit=5,
        graph_depth=2,
    ):

        vector_results = self.embedding.search(
            query=query,
            namespace_id=namespace_id,
            agent_id=agent_id,
            limit=limit,
        )

        memory_ids = [
            item["memory_id"]
            for item in vector_results
        ]

        memories = Memory.objects.filter(
            id__in=memory_ids
        )

        entities = set()

        for memory in memories:

            for link in memory.memory_entities.all():

                entities.add(link.entity)

        expanded_entities = set()

        for entity in entities:

            expanded_entities.add(entity)

            expanded_entities.update(

                self.graph.expand(
                    entity,
                    max_depth=graph_depth,
                )

            )

        related_memories = {}

        for entity in expanded_entities:

            for link in entity.memory_entities.all():

                related_memories[
                    str(link.memory.id)
                ] = link.memory

        return list(
            related_memories.values()
        )