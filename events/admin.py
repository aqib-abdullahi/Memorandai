from django.contrib import admin

from .models import Event, ProcessingLog, FailureLog


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "event_type",
        "entity_type",
        "entity_id",
        "status",
        "created_at",
    )

    search_fields = (
        "event_type",
        "entity_id",
    )

    list_filter = (
        "event_type",
        "status",
    )


@admin.register(ProcessingLog)
class ProcessingLogAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "observation",
        "stage",
        "status",
        "duration_ms",
        "created_at",
    )

    list_filter = (
        "stage",
        "status",
    )

    search_fields = (
        "observation__id",
    )


@admin.register(FailureLog)
class FailureLogAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "observation",
        "stage",
        "error_type",
        "is_resolved",
        "created_at",
    )

    list_filter = (
        "stage",
        "is_resolved",
    )

    search_fields = (
        "error_type",
        "error_message",
    )