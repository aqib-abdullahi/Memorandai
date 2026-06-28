from django.urls import path
from knowledge_graph.views import (
    EntityListView,
    EntityDetailView,
    EntityRelationshipView,
    EntityMemoryView
)

urlpatterns = [
    path(
        "entities/", EntityListView.as_view(), name="entity-list",
    ),
    path(
        "entities/<str:entity_id>/", 
        EntityDetailView.as_view(), 
        name="entity-detail",
    ),
    path(
        "entities/<str:entity_id>/relationships/", 
        EntityRelationshipView.as_view(), 
        name="entity-relationships",
    ),
    path(
        "entities/<str:entity_id>/memories/", 
        EntityMemoryView.as_view(), 
        name="entity-memories",
    ),
]