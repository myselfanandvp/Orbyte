"""Organization-domain read queries."""

from django.db.models import QuerySet

from .models import Department


def get_departments_for_organization(*, organization_id: int) -> QuerySet[Department]:
    """Return departments scoped to one organization."""
    return Department.objects.filter(organization_id=organization_id)
