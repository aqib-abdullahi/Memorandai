from django.contrib import admin
from .models import Memory


@admin.register(Memory)
class MemoryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'memory_type',
        'status',
        'agent',
        "importance_score",
        'created_at'
    )
    
    search_fields = (
        'id',
    )
    
    list_filter = (
        'memory_type',
        'status',
    )


from .models import MemoryContent


@admin.register(MemoryContent)
class MemoryContentAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "memory",
        "embedding_model",
        "created_at",
    )

    search_fields = (
        "content",
    )