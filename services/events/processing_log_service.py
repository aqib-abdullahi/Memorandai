from events.models import ProcessingLog
from django.utils import timezone
from core.choices.observation import ObservationStatus


class ProcessingLogService:
    
    @classmethod
    def start(
        cls,
        observation,
        status,
        stage,
    ):
        return ProcessingLog.objects.create(
            observation=observation,
            stage=stage,
            status=status,
            started_at = timezone.now()
        )
    
    @classmethod
    def complete(
        cls,
        log,
    ):
        log.status = ObservationStatus.COMPLETED
        
        log.completed_at = timezone.now()
        
        duration = (
            log.completed_at - log.created_at
        ).total_seconds()
        
        log.duration_ms = int(duration * 1000)
        
        log.save()
        
        return log