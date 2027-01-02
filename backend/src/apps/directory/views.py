from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember

from .models import EmployeeProfile
from .selectors import get_employee_profiles_for_organization
from .serializers import EmployeeCreateSerializer, EmployeeSerializer
from .services import deactivate_employee


class EmployeeListCreateView(generics.ListCreateAPIView):
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]

    def get_queryset(self):
        return get_employee_profiles_for_organization(
            organization_id=self.request.user.organization_id
        )

    def get_serializer_class(self):
        # Schema generation may inspect a view without an HTTP request.
        request = getattr(self, "request", None)
        if getattr(request, "method", None) == "POST":
            return EmployeeCreateSerializer
        return EmployeeSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [
                IsAuthenticated(),
                IsOrganizationMember(),
                IsOrganizationAdmin(),
            ]
        return super().get_permissions()


class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    http_method_names = ["get", "patch", "delete", "head", "options"]
    serializer_class = EmployeeSerializer
    permission_classes = [
        IsAuthenticated,
        IsOrganizationMember,
        IsOrganizationAdmin,
    ]

    def get_queryset(self):
        return get_employee_profiles_for_organization(
            organization_id=self.request.user.organization_id
        )

    def perform_destroy(self, instance: EmployeeProfile) -> None:
        deactivate_employee(profile=instance, actor_id=self.request.user.pk)
