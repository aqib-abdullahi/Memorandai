from memory.reasoning.models.conflict import Conflict


class ConflictResolutionService:
    
    def resolve(self, evidence):
        
        conflicts = []
        for i in range(len(evidence)):
            left = evidence[i]
            
            for j in range(i + 1, len(evidence)):
                right = evidence[j]
                conflict = self.detect(left, right)
                
                if conflict:
                    conflicts.append(conflicts)
        
        return conflicts
    
    def detect(self, left, right):
        
        if left.memory_id == right.memory_id:
            return None
        
        if left.content == right.content:
            return None
        
        return None