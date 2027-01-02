from django.db import transaction
from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember
from .creation import EmployeeCreateSerializer
from .models import EmployeeProfile
from .serializers import EmployeeSerializer

class EmployeeListCreateView(generics.ListCreateAPIView):
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]
    def get_queryset(self):
        return EmployeeProfile.objects.filter(organization_id=self.request.user.organization_id).select_related("user", "department", "manager")
    def get_serializer_class(self):
        # DRF's schema generator may inspect the view without an HTTP request.
        method = getattr(getattr(self, "request", None), "method", None)
        if method == "POST":
            return EmployeeCreateSerializer
        return EmployeeSerializer
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsOrganizationMember(), IsOrganizationAdmin()]
        return super().get_permissions()

class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember, IsOrganizationAdmin]
    def get_queryset(self):
        return EmployeeProfile.objects.filter(organization_id=self.request.user.organization_id).select_related("user", "department", "manager")
    @transaction.atomic
    def perform_destroy(self, instance):
        if instance.user_id == self.request.user.pk:
            raise ValidationError("You cannot deactivate your own account from the employee directory.")
        instance.user.is_active = False
        instance.user.save(update_fields=["is_active"])
        instance.delete()
