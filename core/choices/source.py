from django.db import models


class SourceType(models.TextChoices):
    CONVERSATION = "conversation", "Conversation"
    DOCUMENT = "document", "Document"
    EMAIL = "email", "Email"
    WEB = "web", "Web"
    API = "api", "API"
    AGENT = "agent", "Agent"
    SYSTEM = "system", "System"
    GITHUB = "github", "GitHub"
    NOTION = "notion", "Notion"

class SourceStatus(models.TextChoices):
    ACTIVE = "active", "Active"
    INACTIVE = "inactive", "Inactive"
    ARCHIVED = "archived", "Archived"