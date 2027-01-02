from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework import serializers
from src.apps.organizations.models import Organization

User = get_user_model()

class RegisterSerializer(serializers.Serializer):
    organization_name = serializers.CharField(max_length=160)
    first_name = serializers.CharField(max_length=150)
    last_name = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=12, max_length=128, trim_whitespace=False)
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
    @transaction.atomic
    def create(self, validated_data):
        organization = Organization.objects.create(name=validated_data.pop("organization_name"))
        return User.objects.create_user(organization=organization, role=User.Role.ORG_ADMIN, **validated_data)

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, trim_whitespace=False)
    def validate(self, attrs):
        user = authenticate(request=self.context.get("request"), username=attrs["email"].strip().lower(), password=attrs["password"])
        if user is None or not user.is_active:
            raise serializers.ValidationError("Invalid email or password.")
        attrs["user"] = user
        return attrs

class UserSerializer(serializers.ModelSerializer):
    organization = serializers.IntegerField(source="organization_id", read_only=True)
    class Meta:
        model = User
        fields = ["id", "email", "first_name", "last_name", "role", "job_title", "organization", "date_joined"]
        read_only_fields = ["id", "email", "role", "organization", "date_joined"]
