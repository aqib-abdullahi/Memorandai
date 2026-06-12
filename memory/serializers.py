from rest_framework import serializers


class StoreMemorySerializer(serializers.Serializer):
    
    namespace_id = serializers.CharField()
    agent_id = serializers.CharField()
    source_id = serializers.CharField()
    content = serializers.CharField(
        max_length=10000
    )