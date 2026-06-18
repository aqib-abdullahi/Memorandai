from memory.embedding.providers.factory import (
    EmbeddingProviderFactory
)
from core.choices.observation import ProcessingStage
from events.models import Event
from core.choices.event import EventType
# from ....services.events.event_service import EventService
from services.events.event_service import EventService
from core.choices.entity import Entitytype


class EmbeddingService:
    
    def generate_for_memory(
        self,
        memory_content
    ):
        provider = (
            EmbeddingProviderFactory.get_provider()
        )
        
        observation = memory_content.memory.observation
        
        EventService.create_event(
            event_type=EventType.EMBEDDING_STARTED,
            entity_type=Entitytype.OBSERVATION,
            entity_id=str(observation.id),
            payload={
                "model": provider.model_name,
            }
        )
        
        # Event.objects.create(
        #     event_type=EventType.EMBEDDING_STARTED,
        #     source=memory_content.memory
        # )
    
        try:
            embedding = provider.generate_embedding(
                memory_content.content
            )
            
            memory_content.embedding = embedding
            
            memory_content.embedding_model = (
                provider.model_name
            )
            
            memory_content.save(
                update_fields=[
                    "embedding",
                    "embedding_model",
                    "updated_at"
                ]
            )
            
            # observation = (
            #     memory_content.memory.observation
            # )
            
            observation.processing_stage = (
                ProcessingStage.EMBEDDING_GENERATED
            )
            
            observation.save(
                update_fields=[
                    "processing_stage",
                    "updated_at"                
                ]
            )
            
            EventService.create_event(
                event_type=EventType.EMBEDDING_GENERATED,
                entity_type=Entitytype.OBSERVATION,
                entity_id=str(observation.id),
                payload={
                "model": provider.model_name,
                }
            )
            
            # Event.objects.create(
            #     event_type=EventType.EMBEDDING_GENERATED,
            #     source=memory_content.memory
            # )
            
            return embedding
        
        except Exception as exc:
            
            EventService.create_event(
                event_type=EventType.EMBEDDING_FAILED,
                entity_type=Entitytype.OBSERVATION,
                entity_id=str(observation.id),
                payload={
                    "model": provider.model_name,
                    "error": str(exc)
                }
            )
            
            # Event.objects.create(
            #     event_type=EventType.EMBEDDING_FAILED,

            #     metadata={
            #         "error": str(exc)
            #     }
            # )
            
            raise

        # observation = (
        #     memory_content.memory.observation
        # )
        
        # observation.processing_stage = (
        #     ProcessingStage.EMBEDDING_GENERATED
        # )
        
        # observation.save(
        #     update_fields=[
        #         "processing_stage",
        #         "updated_at"                
        #     ]
        # )