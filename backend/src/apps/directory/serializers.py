from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import EmployeeProfile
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
        fields = ["id", "user", "email", "first_name", "last_name", "job_title", "role",
            "department", "department_name", "phone", "location", "manager", "created_at"]
        read_only_fields = ["id", "email", "first_name", "last_name", "job_title", "role", "department_name", "created_at"]
    def validate_user(self, value):
        if value.organization_id != self.context["request"].user.organization_id:
            raise serializers.ValidationError("User must belong to your organization.")
        return value
    def validate_department(self, value):
        if value and value.organization_id != self.context["request"].user.organization_id:
            raise serializers.ValidationError("Department must belong to your organization.")
        return value
    def validate_manager(self, value):
        if value and value.organization_id != self.context["request"].user.organization_id:
            raise serializers.ValidationError("Manager must belong to your organization.")
        return value
