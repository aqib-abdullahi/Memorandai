from django.db import models
# from django.db import models

# class EntityType


# class EntityType(models.TextChoices):

#     PERSON = (
#         "person",
#         "Person"
#     )

#     ORGANIZATION = (
#         "organization",
#         "Organization"
#     )

#     LOCATION = (
#         "location",
#         "Location"
#     )

#     DATE = (
#         "date",
#         "Date"
#     )

#     PRODUCT = (
#         "product",
#         "Product"
#     )

#     EVENT = (
#         "event",
#         "Event"
#     )

#     TECHNOLOGY = (
#         "technology",
#         "Technology"
#     )

#     OTHER = (
#         "other",
#         "Other"

class EntityType(models.TextChoices):

    OBSERVATION = (
        "observation",
        "Observation"
    )

    MEMORY = (
        "memory",
        "Memory"
    )

    ENTITY = (
        "entity",
        "Entity"    
    )     
    
    RELATIONSHIP = (
        "relationship",
        "Relationship"
    )