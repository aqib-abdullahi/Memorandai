from django.urls import path

from .views import StoreMemoryView, MemoryDetailView, MemoryListView

urlpatterns = [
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
]