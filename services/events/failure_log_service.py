from events.models import FailureLog


class FailureLogService:
    
    @classmethod
    def create(
        cls,
        observation,
        stage,
        error,
        traceback_text,
    ):
        return FailureLog.objects.create(
            observation=observation,
            stage=stage,
            error=str(error),
            traceback=traceback_text,
        )