from django.shortcuts import render, get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import ListAPIView

from namespaces.models import Namespace
from agents.models import Agent
from sources.models import Source
from core.pagination import MemoryPagination
from core.choices.memory import MemoryStatus

from memory.serializers import (
    StoreMemorySerializer,
    MemoryDetailSerializer,
    MemoryListSerializer,
    UpdateMemorySerializer,
    MemorySearchSerializer
)

from services.observations.observation_service import (
    ObservationService,
    ObservationProcessingService
)

from services.memory.memory_service import (
    MemoryService
)
from services.memory.retrieval_service import MemoryRetrievalService
from memory.retrieval.services.embedding_retrieval_service import EmbeddingRetrievalService
from memory.models import MemoryContent
from memory.tasks import process_memory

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
        
        memory_content = MemoryContent.objects.get(
            memory=memory
        )
        
        # ObservationProcessingService().process_embedding(
        #     memory_content
        # )
        process_memory.delay(
            str(memory.id)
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
    

class MemoryUpdateView(APIView):
    
    def patch(self, request, memory_id):
        
        serializer = UpdateMemorySerializer(
            data=request.data
        )
        
        serializer.is_valid(
            raise_exception=True
        )
        
        memory = (
            MemoryRetrievalService.get_memory(
            memory_id
            )
        )
        
        memory = (
            MemoryService.update_content(
                memory,
                serializer.validated_data["content"]
            )
        )
        
        return Response (
            {
                "id": memory.id,
                "version": memory.version,
                "status": memory.status,
            }
        )


class MemoryArchiveView(APIView):
    
    def post(
        self,
        request,
        memory_id,
    ):
        memory = (
            MemoryRetrievalService.get_memory(
                memory_id
            )
        )
        
        MemoryService.archive(memory)
        
        return Response(
            {
                "status": "archived"
            }
        )

class MemoryDeleteView(APIView):
    
    def delete(
        self,
        request,
        memory_id
    ):
        
        memory = (
            MemoryRetrievalService.get_memory(
                memory_id
            )
        )
        
        MemoryService.delete(memory)
        
        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

class SearchMemoryView(APIView):
    
    def post(self,request):
        serializer = MemorySearchSerializer(
            data=request.data
        )
        
        serializer.is_valid(
            raise_exception=True
        )
        
        results = (
            EmbeddingRetrievalService().search(
                query=serializer.validated_data["query"],
                namespace_id=serializer.validated_data["namespace_id"],
                limit=serializer.validated_data["limit"]
            )
        )
        
        print("RESULTS:", results)
        
        return Response(results)