from django.db import models
from core.models import BaseModel
from core.choices.observation import ProcessingStage, ObservationStatus


class Observation(BaseModel):
    
    namespace = models.ForeignKey(
        "namespaces.Namespace",
        on_delete=models.CASCADE
    )
    
    agent =  models.ForeignKey(
        "agents.Agent",
        on_delete=models.CASCADE
    )
    
    source = models.ForeignKey(
        "sources.Source",
        on_delete=models.CASCADE
    )
    
    raw_content = models.TextField()
    
    status = models.CharField(
        max_length=20,
        default="pending",
        choices=ObservationStatus.choices
    )
    
    processing_stage = models.CharField(
        max_length=50,
        default="received",
        choices=ProcessingStage.choices
    )
    
    class Meta:
        indexes = [

            models.Index(
                fields=["status"]
            ),

            models.Index(
                fields=["processing_stage"]
            ),

            models.Index(
                fields=["agent"]
            ),

            models.Index(
                fields=["namespace"]
            ),
        ]