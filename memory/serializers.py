from rest_framework import serializers
from memory.models import Memory


class StoreMemorySerializer(serializers.Serializer):
    
    namespace_id = serializers.CharField()
    agent_id = serializers.CharField()
    source_id = serializers.CharField()
    content = serializers.CharField(
        max_length=10000
    )
    

class MemoryDetailSerializer(serializers.ModelSerializer):
    
    content = serializers.CharField(
        source="content_record.content"
    )
    
    class Meta:
        model = Memory
        
        fields = [
            "id",
            "memory_type",
            "status",
            "importance_score",
            "confidence_score",
            "version",
            "content",
            "created_at",
        ]
    
class MemoryListSerializer(serializers.ModelSerializer):
    
    content = serializers.CharField(
        source="content_record.content"
    )
    
    class Meta:
        model = Memory
        
        fields = [
            "id",
            "memory_type",
            "status",
            "importance_score",
            "content",
            "created_at",
        ]

class UpdateMemorySerializer(serializers.Serializer):
    
    content = serializers.CharField(
        max_length=10000
    )


class MemorySearchSerializer(serializers.Serializer):
    namespace_id = serializers.CharField()
    query = serializers.CharField()
    limit = serializers.IntegerField(
        default=10
    )