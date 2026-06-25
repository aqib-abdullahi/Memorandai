from knowledge_graph.models import Entity


class EntityService:
    
    @staticmethod
    def get_or_create_entity(namespace,
                             name,
                             entity_type,
                             canonical_name=None,
                             metadata=None
                             ):
        
        entity, _ = Entity.objects.get_or_create(
            namespace=namespace,
            name=name,
            entity_type=entity_type,
            defaults={
                "canonical_name": (canonical_name or name),
                "metadata": metadata or {}
            }
        )
        
        return entity
    
    @staticmethod
    def find_entity(namespace, name):
        
        return Entity.objects.filter(namespace=namespace,
                                     name=name
                                     ).first()
        
    @staticmethod
    def list_entities(namespace, entity_type=None):
        
        queryset = Entity.objects.filter(namespace=namespace)
        
        if entity_type:
            queryset = queryset.filter(entity_type=entity_type)
        
        return queryset