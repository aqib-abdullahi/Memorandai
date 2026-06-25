from knowledge_graph.models import Relationship


class RelationshipRepository:
    
    def create(self,
               namespace,
               source_entity,
               target_entity,
               relationship_type,
               confidence=1.0,
               metadata=None):
        
        relationship = Relationship.objects.create(
            namespace=namespace,
            source_entity=source_entity,
            target_entity=target_entity,
            relationship_type=relationship_type,
            confidence=confidence,
            metadata=metadata or {}
        )
        
        return relationship