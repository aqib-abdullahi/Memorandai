from django.db import models



class EntityType(models.TextChoices):

    PERSON = (
        "person",
        "Person"
    )

    ORGANIZATION = (
        "organization",
        "Organization"
    )

    LOCATION = (
        "location",
        "Location"
    )

    DATE = (
        "date",
        "Date"
    )

    PRODUCT = (
        "product",
        "Product"
    )

    EVENT = (
        "event",
        "Event"
    )

    TECHNOLOGY = (
        "technology",
        "Technology"
    )

    OTHER = (
        "other",
        "Other"
    )