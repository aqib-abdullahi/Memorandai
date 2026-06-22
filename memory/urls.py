from django.urls import path

from .views import (
    StoreMemoryView, 
    MemoryDetailView, 
    MemoryListView,
    MemoryArchiveView,
    MemoryUpdateView,
    MemoryDeleteView,
    SearchMemoryView
)

urlpatterns = [
    path(
        "search/",
        SearchMemoryView.as_view(),
        name="memory-search"
    ),
    path(
        "store/",
        StoreMemoryView.as_view(),
        name="memory-store",

    ),
    path(
        "<str:memory_id>/",
        MemoryDetailView.as_view(),
        name="memory-detail",

    ),
    path(
       "",
        MemoryListView.as_view(),
        name="memory-list",

    ),
    path(
        "<str:memory_id>/update/",
        MemoryUpdateView.as_view(),
        name="memory-update"
    ),
    path(
        "<str:memory_id>/archive/",
        MemoryArchiveView.as_view(),
        name="memory-archive"
    ),
    path(
        "<str:memory_id>/delete/",
        MemoryDeleteView.as_view(),
        name="memory-delete"
    ),
    
]