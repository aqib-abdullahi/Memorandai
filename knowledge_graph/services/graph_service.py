from knowledge_graph.models import EntityRelationship, Entity
from memory.models import Memory
from django.shortcuts import get_object_or_404

class GraphService:
    
    @staticmethod
    def list_entities(namespace):
        return (
            Entity.objects.filter(
                namespace=namespace
            ).order_by("name")
        )
    
    @staticmethod
    def get_entity(name, namespace):
        return Entity.objects.filter(
            namespace=namespace,
            name=name
        ).first()
    
    @staticmethod
    def get_entity_by_id(entity_id):
        return get_object_or_404(
            Entity,
            id=entity_id
        )
    
    @staticmethod
    def get_entity_memories(entity):
        return (
            Memory.objects.filter(
                memory_entities__entity=entity
            ).select_related("content_record")
            .distinct()
        )
    
    @staticmethod
    def get_entity_relationships(entity):
        
        return (
            EntityRelationship.objects.filter(
                source_entity=entity
            ).select_related(
                "target_entity",
                "relationship"
            )
        )
    
    @staticmethod
    def search_entities(namespace, query):
        return (
            Entity.objects.filter(
                namespace=namespace,
                name__icontains=query
            ).order_by("name")
        )