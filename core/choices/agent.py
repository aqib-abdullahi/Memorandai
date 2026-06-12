from django.db import models


class AgentType(models.TextChoices):
    ASSISTANT = "assistant", "Assistant"
    RESEARCHER = "researcher", "Researcher"
    PLANNER = "planner", "Planner"
    CODER = "coder", "Coder"
    MEMORY_MANAGER = "memory_manager", "Memory Manager"
    CUSTOM = "custom", "Custom"