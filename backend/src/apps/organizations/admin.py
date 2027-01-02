from django.contrib import admin

from .models import Department, Organization


class DepartmentInline(admin.TabularInline):
    model = Department
    extra = 0
    fields = ("name", "description", "created_at")
    readonly_fields = ("created_at",)


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "is_active", "created_at", "updated_at")
    list_filter = ("is_active", "created_at")
    search_fields = ("name", "slug")
    readonly_fields = ("created_at", "updated_at")
    inlines = (DepartmentInline,)


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "created_at")
    list_filter = ("organization", "created_at")
    search_fields = ("name", "organization__name", "description")
    autocomplete_fields = ("organization",)
    readonly_fields = ("created_at",)
