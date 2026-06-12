from memory.models import (
    Memory,
    MemoryContent
)
from django.db import transaction
from core.choices.observation import (
    ProcessingStage,
    ObservationStatus,
)
from services.observations.observation_service import ObservationService
from services.events.event_service import EventService
from core.choices.event import EventType


class MemoryService:
    
    @classmethod
    @transaction.atomic
    def create_from_observation(cls, observation):
        memory = Memory.objects.create(
            namespace=observation.namespace,
            agent=observation.agent,
            observation=observation,
        )
        
        MemoryContent.objects.create(
            memory=memory,
            content=observation.raw_content,
        )
        
        ObservationService.update_state(
            observation,
            status=ObservationStatus.PROCESSING,
            stage=ProcessingStage.MEMORY_CREATED
        )
        
        EventService.create_event(
            event_type=EventType.MEMORY_CREATED,
            entity_type="memory",
            entity_id=memory.id,
        )
        
        return memory