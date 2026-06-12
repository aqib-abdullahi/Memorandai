from django.contrib import admin

from .models import Observation


@admin.register(Observation)
class ObservationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "agent",
        "content_preview",
        "status",
        "processing_stage",
        "created_at",
    )

    search_fields = (
        "id",
        "raw_content",
    )

    list_filter = (
        "status",
        "processing_stage",
        "namespace",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
    
    def content_preview(self, obj):
        return obj.raw_content[:80]