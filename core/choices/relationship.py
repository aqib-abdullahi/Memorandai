from django.db import models


class RelationshipType(models.TextChoices):

    WORKS_AT = (
        "works_at",
        "Works At"
    )

    JOINED = (
        "joined",
        "Joined"
    )

    LEFT = (
        "left",
        "Left"
    )

    CREATED = (
        "created",
        "Created"
    )

    LOCATED_IN = (
        "located_in",
        "Located In"
    )

    OWNS = (
        "owns",
        "Owns"
    )

    RELATED_TO = (
        "related_to",
        "Related To"
    )