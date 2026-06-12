from events.models import Event


class EventService:
    
    @classmethod
    def create_event(
        cls,
        event_type,
        entity_type,
        entity_id,
        payload=None,
    ):
        if payload is None:
            payload = {}
        
        return Event.objects.cerate(
            event_type=event_type,
            entity_type=entity_type,
            entity_id=entity_id,
            payload=payload
        )