from knowledge_graph.models import MemoryEntity


class MemoryEntityService:
    
    @staticmethod
    def link(memory, entity, confidence_score=1.0):
        
        relation, _ = (
            MemoryEntity.objects.get_or_create(
                memory=memory,
                entity=entity,
                defaults={
                    "confidence_Score": confidence_score
                }
            
            )
        )
        
        return relation

    @staticmethod
    def get_memory_entities(memory):
        return MemoryEntity.objects.filter(memory=memory).select_related("entity")

    @staticmethod
    def get_entity_memories(entity):
        return MemoryEntity.objects.filter(
            entity=entity
        ).select_related("memory")