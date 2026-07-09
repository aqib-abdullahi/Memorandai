from memory.models import Memory
from knowledge_graph.models import Entity
from memory.retrieval.retrieval_result import RetrievalResult
from memory.retrieval.services.embedding_retrieval_service import (
    EmbeddingRetrievalService,
)
from knowledge_graph.services.path_traversal_service import (
    PathTraversalService
)


class GraphRetrievalService:

    def __init__(self):

        self.embedding = EmbeddingRetrievalService()
        self.graph = PathTraversalService()

    def retrieve(self,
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

        retrieval_results = []
        seen_memory_ids = set()
        seed_entities = set()

        # Vector Results
        for item in vector_results:

            memory = (
                Memory.objects
                .prefetch_related(
                    "memory_entities__entity"
                )
                .select_related(
                    "content_record"
                )
                .get(id=item["memory_id"])
            )

            retrieval_results.append(
                RetrievalResult(
                    memory=memory,
                    retrieval_type="vector",
                    score=1 - item["distance"],
                )
            )

            seen_memory_ids.add(memory.id)
            for link in memory.memory_entities.all():
                seed_entities.add(link.entity)

        
        # Graph Expansion
        expanded_paths = []
        for entity in seed_entities:
            expanded_paths.extend(
                self.graph.expand(entity, max_depth=graph_depth)
            )
        
        for item in expanded_paths:
            edge = item["edge"]
            if edge.memory is None:
                continue
            memory = edge.memory
            if memory.id in seen_memory_ids:
                continue
            seen_memory_ids.add(memory.id)
            retrieval_results.append(
                RetrievalResult(
                    memory=memory,
                    retrieval_type="graph",
                    depth=item["depth"],
                    path=item["path"],
                )
            )
        # for item in expanded_paths:
        #     entity = item["entity"]
        #     for link in entity.memory_entities.all():
        #         if link.memory.id in seen_memory_ids:
        #             continue
        #         seen_memory_ids.add(link.memory.id)
        #         retrieval_results.append(
        #             RetrievalResult(
        #                 memory=memory,
        #                 retrieval_type="graph",
        #                 depth=item["depth"],
        #                 path=item["path"],
        #             )

        #         )

        return retrieval_results