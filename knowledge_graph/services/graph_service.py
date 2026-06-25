from knowledge_graph.models import EntityRelationship

class GraphService:
    
    @staticmethod
    def related_entities(entity):
        
        return (
            EntityRelationship.objects.filter(
                source_entity=entity
            ).select_related(
                "target_entity",
                "relationship"
            )
        )