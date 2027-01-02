from django.contrib import admin

from .models import EmployeeProfile


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "organization", "department", "manager", "phone", "location", "created_at")
    list_filter = ("organization", "department", "created_at")
    search_fields = (
        "user__email",
        "user__first_name",
        "user__last_name",
        "phone",
        "location",
    )
    autocomplete_fields = ("user", "organization", "department", "manager")
    readonly_fields = ("created_at",)
