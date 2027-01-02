"""Account-domain business operations."""

from django.contrib.auth import get_user_model
from django.db import transaction

from src.apps.organizations.models import Organization

User = get_user_model()


@transaction.atomic
def register_organization_admin(*, organization_name: str, user_data: dict) -> User:
    """Create an organization and its first administrator atomically."""
    organization = Organization.objects.create(name=organization_name)
    return User.objects.create_user(
        organization=organization,
        role=User.Role.ORG_ADMIN,
        **user_data,
    )
