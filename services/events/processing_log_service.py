from events.models import ProcessingLog
from django.utils import timezone


class ProcessingLog:
    
    @classmethod
    def start(
        cls,
        observation,
        stage,
    ):
        return ProcessingLog.objects.create(
            observation=observation,
            stage=stage,
            status="running"
        )
    
    @classmethod
    def complete(
        cls,
        log,
    ):
        log.status = "completed"
        
        log.completed_at = timezone.now()
        
        duration = (
            log.completed_at - log.created_at
        ).total_seconds()
        
        log.duration_ms = int(duration * 1000)
        
        log.save()
        
        return log