from django.contrib import admin

from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "organization",
        "status",
        "owner",
        "created_at",
        "updated_at",
    )
    list_filter = ("status", "organization", "created_at")
    search_fields = ("name", "slug", "description", "organization__name", "owner__email")
    autocomplete_fields = ("organization", "owner", "members")
    filter_horizontal = ("members",)
    readonly_fields = ("created_at", "updated_at")
