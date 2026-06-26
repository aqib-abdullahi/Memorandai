from django.db import models

class EventType(models.TextChoices):
    
    # Observation
    OBSERVATION_CREATED = (
        "observation_created",
        "Observation Created"
    )
    
    OBSERVATION_UPDATED = (
        "observation_updated",
        "Observation Updated"
    )
    
    OBSERVATION_FAILED = (
        "observation_failed",
        "Observation Failed"
    )
    
    # Memory
    MEMORY_CREATED = (
        "memory_created",
        "Memory Created"
    )
    
    MEMORY_UPDATED = (
        "memory_updated",
        "Memory Updated"
    )
    
    MEMORY_ARCHIVED = (
        "memory_archived",
        "Memory Archived"
    )

    MEMORY_DELETED = (
        "memory_deleted",
        "Memory Deleted"
    )
    
    # Embedding
    EMBEDDING_STARTED = (
        "embedding_started",
        "Embedding Started"
    )
    
    EMBEDDING_GENERATED = (
        "embedding_generated",
        "Embedding Generated"
    )
    
    EMBEDDING_FAILED = (
        "embedding_failed",
        "Embedding Failed"
    )
    
    # Entities
    ENTITY_CREATED = (
        "entity_created",
        "Entity Created"
    )
    
    ENTITY_UPDATED = (
        "entity_updated",
        "Entity Updated"
    )
    
    ENTITY_EXTRACTION = (
        "entity_extraction",
        "Entity Extraction"
    )
    
    ENTITY_EXTRACTION_STARTED = (
        "entity_extraction_started",
        "Entity Extraction Started"
    )
    
    ENTITY_EXTRACTION_COMPLETED = (
        "entity_extraction_completed",
        "Entity Extraction Completed"
    )
    
    ENTITY_EXTRACTION_FAILED = (
        "entity_extraction_failed",
        "Entity Extraction Failed"
    )
    
    # Relationships
    RELATIONSHIP_CREATED = (
        "relationship_created",
        "Relationship Created"
    )
    
    RELATIONSHIP_UPDATED = (
        "relationship_updated",
        "Relationship Updated"
    )
    
    RELATIONSHIP_EXTRACTION_STARTED = (
        "relationship_extraction_started",
        "Relationship Extraction Started"
    )
    
    RELATIONSHIP_EXTRACTION_COMPLETED = (
        "relationship_extraction_completed",
        "Relationship Extraction Completed"
    )
    
    RELATIONSHIP_EXTRACTION_FAILED = (
        "relationship_extraction_failed",
        "Relationship Extraction Failed"
    )
    
    # Reflection
    REFLECTION_STARTED = (
        "reflection_started",
        "Reflection Started"
    )
    
    REFLECTION_COMPLETED = (
        "reflection_completed",
        "Reflection Completed"
    )
    
    REFLECTION_FAILED = (
        "reflection_failed",
        "Reflection Failed"
    )
    
    
# class Status(models.TextChoices):
#         PENDING = "pending", "Pending"
#         RUNNING = "running", "Running"
#         COMPLETED = "completed", "Completed"
#         FAILED = "failed", "Failed"
    
# class ProcessingStage(models.TextChoices):
#     RECEIVED = "received", "Received"
#     MEMORY_CREATED = "memory_created", "Memory Created"
#     EMBEDDING_GENERATED = "embedding_generated", "Embedding Generated"
#     ENTITIES_EXTRACTED = "entities_extracted", "Entities Extracted"
#     RELATIONSHIPS_CREATED = "relationships_created", "Relationships Created"
#     COMPLETED = "completed", "Completed"