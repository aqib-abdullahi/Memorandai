from django.db import models


class ObservationStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    PROCESSING = "processing", "Processing"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"

class ProcessingStage(models.TextChoices):
    RECEIVED = "received", "Received"
    MEMORY_CREATED = "memory_created", "Memory Created"
    EMBEDDING_GENERATED = "embedding_generated", "Embedding Generated"
    ENTITY_EXTRACTION = "entity_extraction", "Entity Extraction"
    ENTITY_EXTRACTION_STARTED = "entity_extraction_started", "Entity Extraction Started"
    ENTITIES_EXTRACTED = "entities_extracted", "Entities Extracted"
    RELATIONSHIP_EXTRACTION = "relationship_extraction", "Relationship Extraction"
    RELATIONSHIPS_CREATED = "relationships_created", "Relationships Created"
    SUMMARY_GENERATED = "summary_generated", "Summary Generated"
    REFLECTION_COMPLETED = "reflection_completed", "Reflection Completed"
    KNOWLEDGE_CONSOLIDATED = "knowledge_consolidated", "Knowledge Consolidated"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"
    