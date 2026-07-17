import time
from knowledge_graph.services.graph_retrieval_service import (
    GraphRetrievalService
)
from memory.reasoning.services.evidence_builder_service import (
    EvidenceBuilderService
)
from memory.reasoning.services.evidence_ranking_service import (
    EvidenceRankingService
)
from memory.reasoning.models.reasoning_result import ReasoningResult


class ReasoningService:
    
    def __init__(self):
        
        self.retrieval = GraphRetrievalService()
        self.builder = EvidenceBuilderService()
        self.ranker = EvidenceRankingService()
        
    def reason(self, query, namespace_id, agent_id=None, limit=5):
        
        start = time.perf_counter()
        retrieval_results = self.retrieval.retrieve(
            query=query,
            namespace_id=namespace_id,
            agent_id=agent_id,
            limit=limit,
        )
        
        evidence = self.builder.build(
            retrieval_results
        )
        
        ranked = self.ranker.rank(evidence)
        end = time.perf_counter()
        
        return ReasoningResult(
            query=query,
            evidence=ranked,
            confidence=ranked[0].final_score if ranked else 0,
            execution_time=end - start,
        )