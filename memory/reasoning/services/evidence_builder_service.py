from memory.reasoning.models.evidence import Evidence

class EvidenceBuilderService:
    
    def build(self, retrieval_results):
        evidence = []
        for result in retrieval_results:
            memory = result.memory
            evidence.append(
                Evidence(
                    memory_id=str(memory.id),
                    memory=result.memory,
                    content=result.memory.content_record.content,
                    retrieval_type=result.retrieval_type,
                    score=result.score,
                    importance=result.memory.importance_score,
                    confidence=result.memory.confidence_score,
                    timestamp=memory.created_at,
                    depth=result.depth,
                    path=result.path,
                )
            )
        
        return evidence