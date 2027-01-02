"""Knowledge-source read queries."""

from django.db.models import Q, QuerySet

from src.apps.accounts.models import User

from .models import KnowledgeSource


def get_knowledge_sources_for_user(*, user: User) -> QuerySet[KnowledgeSource]:
    """Return knowledge sources visible to a user within their organization."""
    queryset = KnowledgeSource.objects.filter(organization_id=user.organization_id)

    privileged_roles = {
        User.Role.ORG_ADMIN,
        User.Role.HR,
        User.Role.MANAGER,
        User.Role.PLATFORM_ADMIN,
    }
    if user.role not in privileged_roles:
        queryset = queryset.filter(
            Q(visibility=KnowledgeSource.Visibility.ORGANIZATION)
            | Q(project__members=user)
            | Q(project__owner=user)
        )

    return queryset.select_related("project", "uploaded_by").distinct()
