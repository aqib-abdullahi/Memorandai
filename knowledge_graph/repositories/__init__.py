from knowledge_graph.models import Entity


class EntityRepository:
    
    def get_or_create(self, 
                      namespace, 
                      name,
                      entity_type,
                      metadata=None):
        
        entity, _ = Entity.objects.get_or_create(
            namespace=namespace,
            name=name,
            entity_type=entity_type,
            defaults={
                "metadata": metadata or {}
            }
        )
        
        return entity