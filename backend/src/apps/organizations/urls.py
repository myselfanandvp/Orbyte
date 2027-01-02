"""Organization and department resource endpoints."""

from django.urls import path

from .views import (
    DepartmentDetailView,
    DepartmentListCreateView,
    OrganizationDetailView,
)

urlpatterns = [
    # Organization resource
    path("me/", OrganizationDetailView.as_view(), name="organization-me"),

    # Department resource
    path("departments/", DepartmentListCreateView.as_view(), name="department-list-create"),
    path(
        "departments/<int:pk>/",
        DepartmentDetailView.as_view(),
        name="department-detail",
    ),
]
