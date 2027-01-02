from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember
from .models import Department
from .serializers import DepartmentSerializer, OrganizationSerializer

class OrganizationDetailView(generics.RetrieveAPIView):
    serializer_class = OrganizationSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]
    def get_object(self):
        return self.request.user.organization

class DepartmentListCreateView(generics.ListCreateAPIView):
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]
    def get_queryset(self):
        return Department.objects.filter(organization_id=self.request.user.organization_id)
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsOrganizationMember(), IsOrganizationAdmin()]
        return super().get_permissions()
    def perform_create(self, serializer):
        serializer.save(organization=self.request.user.organization)

class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember, IsOrganizationAdmin]
    def get_queryset(self):
        return Department.objects.filter(organization_id=self.request.user.organization_id)
