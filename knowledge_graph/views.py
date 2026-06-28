from django.shortcuts import render, get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response

from namespaces.models import Namespace

from knowledge_graph.models import Entity
from knowledge_graph.serializers import (
    EntitySerializer,
    EntityRelationshipSerializer
)

from knowledge_graph.services.graph_service import GraphService


class EntityListView(APIView):
    
    def get(self, request):
        
        namespace_id = request.GET.get("namespace_id")
        namespace = get_object_or_404(Namespace, id=namespace_id)
        entities = GraphService.list_entities(namespace)
        serializer = EntitySerializer(entities, many=True)
        
        return Response(serializer.data)

class EntityDetailView(APIView):
    
    def get(self, request, entity_id):
        
        entity = GraphService.get_entity_by_id(entity_id)
        serializer = EntitySerializer(entity)
        
        return Response(serializer.data)

class EntityRelationshipView(APIView):
    
    def get(self, request, entity_id):
        
        entity = GraphService.get_entity_by_id(entity_id)
        relationships = (
            GraphService.get_entity_relationships(entity)
        )
        serializer = (
            EntityRelationshipSerializer(
                relationships,
                many=True,
            )
        )
        
        return Response(serializer.data)

class EntityMemoryView(APIView):
    
    def get(self, request, entity_id):
        
        entity = (
            GraphService.get_entity_by_id(entity_id)
        )
        
        memories = GraphService.get_entity_memories(entity)
        
        return Response (
            [
                {
                    "id": str(memory.id),
                    "content": (
                        memory.content_record.content
                    ),
                }
                for memory in memories
            ]
        )