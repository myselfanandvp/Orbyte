from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from src.apps.organizations.models import Department

from .models import EmployeeProfile
from .services import create_employee

User = get_user_model()


class EmployeeSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    first_name = serializers.CharField(source="user.first_name", read_only=True)
    last_name = serializers.CharField(source="user.last_name", read_only=True)
    job_title = serializers.CharField(source="user.job_title", read_only=True)
    role = serializers.CharField(source="user.role", read_only=True)
    department_name = serializers.CharField(source="department.name", read_only=True)

    class Meta:
        model = EmployeeProfile
        fields = [
            "id",
            "user",
            "email",
            "first_name",
            "last_name",
            "job_title",
            "role",
            "department",
            "department_name",
            "phone",
            "location",
            "manager",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "job_title",
            "role",
            "department_name",
            "created_at",
        ]

    def validate_department(self, value: Department | None) -> Department | None:
        organization_id = self.context["request"].user.organization_id
        if value and value.organization_id != organization_id:
            raise serializers.ValidationError(
                "Department must belong to your organization."
            )
        return value

    def validate_manager(self, value):
        organization_id = self.context["request"].user.organization_id
        if value and value.organization_id != organization_id:
            raise serializers.ValidationError(
                "Manager must belong to your organization."
            )
        return value


class EmployeeCreateSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    user_id = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    email = serializers.EmailField()
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    job_title = serializers.CharField(max_length=120, required=False, allow_blank=True)
    role = serializers.ChoiceField(
        choices=[
            User.Role.ORG_ADMIN,
            User.Role.MANAGER,
            User.Role.HR,
            User.Role.EMPLOYEE,
        ],
        default=User.Role.EMPLOYEE,
    )
    password = serializers.CharField(
        write_only=True,
        min_length=12,
        max_length=128,
        trim_whitespace=False,
    )
    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all(),
        required=False,
        allow_null=True,
    )
    phone = serializers.CharField(max_length=32, required=False, allow_blank=True)
    location = serializers.CharField(max_length=120, required=False, allow_blank=True)
    manager = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        required=False,
        allow_null=True,
    )

    def validate_email(self, value: str) -> str:
        normalized = value.strip().lower()
        if User.objects.filter(email__iexact=normalized).exists():
            raise serializers.ValidationError(
                "An account with this email already exists."
            )
        return normalized

    def validate_password(self, value: str) -> str:
        try:
            validate_password(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages)) from exc
        return value

    def validate(self, attrs: dict) -> dict:
        organization_id = self.context["request"].user.organization_id
        department = attrs.get("department")
        manager = attrs.get("manager")

        if department and department.organization_id != organization_id:
            raise serializers.ValidationError(
                {"department": "Department must belong to your organization."}
            )
        if manager and manager.organization_id != organization_id:
            raise serializers.ValidationError(
                {"manager": "Manager must belong to your organization."}
            )
        return attrs

    def create(self, validated_data: dict) -> EmployeeProfile:
        organization = self.context["request"].user.organization
        return create_employee(
            organization=organization,
            validated_data=validated_data,
        )
