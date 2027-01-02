from django.contrib import admin

from .models import KnowledgeSource


@admin.register(KnowledgeSource)
class KnowledgeSourceAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "organization",
        "project",
        "source_type",
        "visibility",
        "status",
        "uploaded_by",
        "created_at",
    )
    list_filter = ("status", "visibility", "source_type", "organization", "created_at")
    search_fields = ("title", "description", "storage_key", "organization__name")
    autocomplete_fields = ("organization", "project", "uploaded_by")
    readonly_fields = ("created_at", "updated_at")
