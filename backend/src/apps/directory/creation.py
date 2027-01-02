from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework import serializers
from src.apps.organizations.models import Department
from .models import EmployeeProfile

User = get_user_model()

class EmployeeCreateSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    user_id = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    email = serializers.EmailField()
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    job_title = serializers.CharField(max_length=120, required=False, allow_blank=True)
    role = serializers.ChoiceField(choices=[User.Role.ORG_ADMIN, User.Role.MANAGER, User.Role.HR, User.Role.EMPLOYEE], default=User.Role.EMPLOYEE)
    password = serializers.CharField(write_only=True, min_length=12, max_length=128, trim_whitespace=False)
    department = serializers.PrimaryKeyRelatedField(queryset=Department.objects.all(), required=False, allow_null=True)
    phone = serializers.CharField(max_length=32, required=False, allow_blank=True)
    location = serializers.CharField(max_length=120, required=False, allow_blank=True)
    manager = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), required=False, allow_null=True)

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("An account with this email already exists.")
        return value

    def validate_password(self, value):
        try:
            validate_password(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages)) from exc
        return value

    def validate(self, attrs):
        organization_id = self.context["request"].user.organization_id
        department = attrs.get("department")
        manager = attrs.get("manager")
        if department and department.organization_id != organization_id:
            raise serializers.ValidationError({"department": "Department must belong to your organization."})
        if manager and manager.organization_id != organization_id:
            raise serializers.ValidationError({"manager": "Manager must belong to your organization."})
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        request_user = self.context["request"].user
        profile_data = {key: validated_data.pop(key) for key in ("department", "phone", "location", "manager") if key in validated_data}
        user = User.objects.create_user(organization=request_user.organization, **validated_data)
        return EmployeeProfile.objects.create(user=user, organization=request_user.organization, **profile_data)
