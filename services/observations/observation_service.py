from observations.models import Observation
from core.choices.observation import(
    ObservationStatus,
    ProcessingStage,
)
from core.choices.event import EventType
from services.events.event_service import EventService
from memory.embedding.services.embedding_service import(
    EmbeddingService
)
from memory.models import Memory


class ObservationService:
    
    @classmethod
    def create(
        cls,
        namespace,
        agent,
        source,
        content,
    ):
        observation = Observation.objects.create(
            namespace=namespace,
            agent=agent,
            source=source,
            raw_content=content,
            status=ObservationStatus.PENDING,
            processing_stage=ProcessingStage.RECEIVED,
        )
        EventService.create_event(
            event_type=EventType.OBSERVATION_CREATED,
            entity_type="observation",
            entity_id=observation.id
        )
        
        return observation
    
    @classmethod
    def update_state(
        cls,
        observation,
        status=None,
        stage=None,
    ):
        
        if status:
            observation.status = status
        
        if stage:
            observation.processing_stage = stage
        
        observation.save(
            update_fields=[
                "status",
                "processing_stage",
            ]
        )
        
        return observation


from knowledge_graph.services.entity_extraction_service import (
    EntityExtractionService
)

from knowledge_graph.services.entity_processing_service import (
    EntityProcessingService
)
from knowledge_graph.services.relationship_processing_service import (
    RelationshipProcessingService
)

class ObservationProcessingService:
    
    def process(self, memory):
        
        self.process_embedding(memory)
        
        self.process_entity(memory)
        
        self.process_relationships(memory)
        
    
    def process_embedding(self, memory):
        
        EmbeddingService().generate_for_memory(memory_content=memory.content_record)
    
    def process_entity(self, memory):
        
        EntityProcessingService().process(memory)
    
    def process_relationships(self, memory):
        
        RelationshipProcessingService().process(memory)