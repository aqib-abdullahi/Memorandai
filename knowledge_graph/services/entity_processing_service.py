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

from knowledge_graph.services.entity_extraction_service import (
    EntityExtractionService
)

class EntityProcessingService:
    
    def process(self, memory):
        
        observation = memory.observation
        
        EventService.create_event(
            event_type=(
                EventType.ENTITY_EXTRACTION_STARTED
            ),
            entity_type=EventEntityType.OBSERVATION,
            entity_id=(observation.id)
        )
        
        try:
            log = (
                ProcessingLogService.start(
                    observation=observation,
                    stage=(
                        ProcessingStage.ENTITY_EXTRACTION
                    ),
                    status=(
                        ObservationStatus.PROCESSING
                    )
                )
            )
            
            entities = (
                EntityExtractionService().process_memory(memory)
            )
            
            observation.processing_stage = ProcessingStage.ENTITY_EXTRACTION

            observation.save(
                update_fields=[
                    "processing_stage",
                    "updated_at"
                ]
            )
            
            ProcessingLogService.complete(log)
            
            EventService.create_event(
                event_type=(
                    EventType.ENTITY_EXTRACTION_COMPLETED
                ),
                entity_type=(
                    EventEntityType.OBSERVATION
                ),
                entity_id=(observation.id),
                payload={
                    "entity_count": len(entities)
                }
            )
            
            return entities
        
        except Exception as exc:
            
            FailureLogService.create(
                observation=observation,
                stage=(
                    ProcessingStage.ENTITY_EXTRACTION
                ),
                error_type=(
                    type(exc).__name__
                ),
                error_message=str(exc)
            )
            
            EventService.create_event(
                event_type=(
                    EventType.ENTITY_EXTRACTION_FAILED
                ),
                entity_type=EventEntityType.OBSERVATION,
                entity_id=str(observation.id),
                payload={
                    "error": str(exc)
                }
            )
            
            raise