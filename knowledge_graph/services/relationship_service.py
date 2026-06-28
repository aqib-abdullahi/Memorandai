from knowledge_graph.models import Relationship


class RelationshipService:
    
    @staticmethod
    def get_or_create(relationship_name):
        
        relationship, _ = (
            Relationship.objects.get_or_create(
                name=relationship_name.strip().lower()
            )
        )
        
        return relationship