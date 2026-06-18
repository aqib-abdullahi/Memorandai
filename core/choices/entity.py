from django.db import models


class Entitytype(models.TextChoices):
    
    OBSERVATION = "observation"
    MEMORY = "memory"
    ENTITY = "entity"
    RELATIONSHIP = "relationship"