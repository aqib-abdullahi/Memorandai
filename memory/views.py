from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView

from namespaces.models import Namespace
from agents.models import Agent
from sources.models import Source
from core.pagination import MemoryPagination

from memory.serializers import (
    StoreMemorySerializer,
    MemoryDetailSerializer,
    MemoryListSerializer
)

from services.observations.observation_service import (
    ObservationService
)

from services.memory.memory_service import (
    MemoryService
)
from services.memory.retrieval_service import MemoryRetrievalService

class StoreMemoryView(APIView):
    
    def post(self, request):
        
        serializer = StoreMemorySerializer(
            data=request.data
        )
        
        serializer.is_valid(
            raise_exception=True
        )
        
        data = serializer.validated_data
        
        namespace = get_object_or_404(
            Namespace,
            id=data["namespace_id"]
        )
        
        agent = get_object_or_404(
            Agent,
            id=data["agent_id"]
        )
        
        source = get_object_or_404(
            Source,
            id=data["source_id"]
        )
        
        observation = (
            ObservationService.create(
                namespace=namespace,
                agent=agent,
                source=source,
                content=data["content"]
            )
        )
        
        memory = (
            MemoryService.create_from_observation(
                observation
            )
        )
        
        return Response (
            {
                "observation_id": observation.id,
                "memory_id": memory.id,
                "status": "accepted",
            },
            status=status.HTTP_201_CREATED
        )


class MemoryDetailView(APIView):
    
    def get(self, request, memory_id):
        
        memory = (
            MemoryRetrievalService.get_memory(
                memory_id
            )
        )
        
        serializer = (
            MemoryDetailSerializer(memory)
        )
        
        return Response(serializer.data)

class MemoryListView(ListAPIView):
    
    serializer_class = (MemoryListSerializer)
    
    pagination_class = (MemoryPagination)
    
    def get_queryset(self):
        
        return (
            MemoryRetrievalService.list_memories(
                namespace_id=self.request.GET.get(
                    "namespace_id"
                ),
                agent_id=self.request.GET.get(
                    "agent_id"
                ),
                memory_type=self.request.GET.get(
                    "memory_type"
                ),
                status=self.request.GET.get(
                    "status"
                ),
            )
        )