class EvidenceRankingService:
    
    VECTOR_WEIGHT = 0.5
    IMPORTANCE_WEIGHT = 0.2
    CONFIDENCE_WEIGHT = 0.2
    GRAPH_WEIGHT = 0.1
    
    def rank(self, evidence):
        
        for item in evidence:
            
            item.final_score = self.calculate_score(item)
            
        return sorted(
            evidence,
            key=lambda x:x.final_score,
            reverse=True
        )
    
    def calculate_score(self, evidence):
        similarity = evidence.score or 0
        graph_bonus = 0
        
        if evidence.retrieval_type == "graph":
            graph_bonus = 1 / (evidence.depth + 1)
        
        return (
            similarity * self.VECTOR_WEIGHT
            + evidence.importance * self.IMPORTANCE_WEIGHT
            + evidence.confidence * self.CONFIDENCE_WEIGHT
            + graph_bonus * self.GRAPH_WEIGHT
        )