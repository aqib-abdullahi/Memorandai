from services.events.event_service import EventService
from services.events.processing_log_service import ProcessingLogService
from services.events.failure_log_service import FailureLogService

from core.choices.event import EventType
from core.choices.entity import (
    EntityType as EventEntityType
)
from core.choices.observation import (
    ProcessingStage,
    ObservationStatus
)

from knowledge_graph.services.relationship_extraction_service import (
    RelationshipExtractionService
)

class RelationshipProcessingService:
    
    def process(self, memory):
        
        observation = memory.observation
        
        EventService.create_event(
            event_type=(
                EventType.RELATIONSHIP_EXTRACTION_STARTED
            ),
            entity_type=EventEntityType.RELATIONSHIP,
            entity_id=(observation.id)
        )
        
        try:
            log = (
                ProcessingLogService.start(
                    observation=observation,
                    stage=(
                        ProcessingStage.RELATIONSHIP_EXTRACTION
                    ),
                    status=(
                        ObservationStatus.PROCESSING
                    )
                )
            )
            
            relationships = (
                RelationshipExtractionService().process_memory(memory)
            )
            
            observation.processing_stage = ProcessingStage.RELATIONSHIP_EXTRACTION

            observation.save(
                update_fields=[
                    "processing_stage",
                    "updated_at"
                ]
            )
            
            ProcessingLogService.complete(log)
            
            EventService.create_event(
                event_type=(
                    EventType.RELATIONSHIP_EXTRACTION_COMPLETED
                ),
                entity_type=(
                    EventEntityType.OBSERVATION
                ),
                entity_id=(observation.id),
                payload={
                    "entity_count": len(relationships)
                }
            )
            
            return relationships
        
        except Exception as exc:
            
            FailureLogService.create(
                observation=observation,
                stage=(
                    ProcessingStage.RELATIONSHIP_EXTRACTION
                ),
                error_type=(
                    type(exc).__name__
                ),
                error_message=str(exc)
            )
            
            EventService.create_event(
                event_type=(
                    EventType.RELATIONSHIP_EXTRACTION_FAILED
                ),
                entity_type=EventEntityType.OBSERVATION,
                entity_id=str(observation.id),
                payload={
                    "error": str(exc)
                }
            )
            
            raise