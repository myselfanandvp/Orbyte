"""Project-domain read queries."""

from django.db.models import QuerySet

from .models import Project


def get_projects_for_organization(*, organization_id: int) -> QuerySet[Project]:
    """Return organization-scoped projects with owners and members loaded."""
    return (
        Project.objects.filter(organization_id=organization_id)
        .select_related("owner")
        .prefetch_related("members")
    )
