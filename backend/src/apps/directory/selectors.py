"""Employee-directory read queries."""

from django.db.models import QuerySet

from .models import EmployeeProfile


def get_employee_profiles_for_organization(
    *, organization_id: int
) -> QuerySet[EmployeeProfile]:
    """Return organization-scoped employee profiles with related data loaded."""
    return (
        EmployeeProfile.objects.filter(organization_id=organization_id)
        .select_related("user", "department", "manager")
    )
