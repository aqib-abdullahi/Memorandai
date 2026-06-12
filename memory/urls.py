from django.urls import path

from .views import StoreMemoryView

urlpatterns = [
    path(
        "store/",
        StoreMemoryView.as_view(),
        name="memory-store",

    ),
]