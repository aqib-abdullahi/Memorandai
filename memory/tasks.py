from celery import shared_task

from observations.models import Observation
from services.observations.observation_service import(
    ObservationProcessingService
)
from memory.models import Memory


@shared_task
def process_memory(memory_id):
    
    # observation = Observation.objects.get(
    #     id=observation_id
    # )
    memory = Memory.objects.get(id=memory_id)
    
    # memory = observation.memory_set.first()
    # ObservationProcessingService().process(memory)
    
    ObservationProcessingService().process(memory)
    
    