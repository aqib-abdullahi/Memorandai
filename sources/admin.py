from django.contrib import admin

from .models import Source


@admin.register(Source)
class SourceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "title",
        "source_type",
        "namespace",
        "created_at",
    )

    search_fields = (
        "title",
        "external_id",
    )

    list_filter = (
        "source_type",
        "namespace",
    )