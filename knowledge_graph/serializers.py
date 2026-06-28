from rest_framework import serializers

from knowledge_graph.models import (
    Entity,
    Relationship,
    EntityRelationship
)

class EntitySerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Entity

        fields = [
            "id",
            "name",
            "canonical_name",
            "entity_type",
            "metadata",
            "created_at",
        ]

class RelationshipSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Relationship
        fields = [
            "id",
            "name",
            "description",
            "is_symmetric",
        ]

class EntityRelationshipSerializer(serializers.ModelSerializer):
    
    source = serializers.CharField(source="source_entity.name")
    target = serializers.CharField(source="target_entity.name")    
    relationship = serializers.CharField(source="relationship.name")
    
    class Meta:
        model = EntityRelationship
        fields = [
            "id",
            "source",
            "relationship",
            "target",
            "confidence_score",
            "metadata",
        ]