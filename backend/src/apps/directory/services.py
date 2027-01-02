"""Employee-directory business operations."""

from typing import Any

from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework.exceptions import ValidationError

from src.apps.organizations.models import Organization

from .models import EmployeeProfile

User = get_user_model()


@transaction.atomic
def create_employee(
    *, organization: Organization, validated_data: dict[str, Any]
) -> EmployeeProfile:
    """Create an employee account and profile as one atomic operation."""
    employee_data = validated_data.copy()
    profile_fields = ("department", "phone", "location", "manager")
    profile_data = {
        key: employee_data.pop(key)
        for key in profile_fields
        if key in employee_data
    }
    user = User.objects.create_user(organization=organization, **employee_data)
    return EmployeeProfile.objects.create(
        user=user,
        organization=organization,
        **profile_data,
    )


@transaction.atomic
def deactivate_employee(*, profile: EmployeeProfile, actor_id: int) -> None:
    """Deactivate an employee and remove their directory profile atomically."""
    if profile.user_id == actor_id:
        raise ValidationError(
            "You cannot deactivate your own account from the employee directory."
        )

    profile.user.is_active = False
    profile.user.save(update_fields=["is_active"])
    profile.delete()
