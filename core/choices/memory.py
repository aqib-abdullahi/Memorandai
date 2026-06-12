from django.db import models


class MemoryType(models.TextChoices):
    WORKING = "working", "Working"
    SEMANTIC = "semantic", "Semanticc"
    EPISODIC = "episodic", "Episodic"
    PROCEDURAL = "procedural", "Procedural"

class MemoryStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    ARCHIVED = "archived", "Archived"
    DELETED = "deleted", "Deleted"