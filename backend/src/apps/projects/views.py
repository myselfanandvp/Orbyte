from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember

from .selectors import get_projects_for_organization
from .serializers import ProjectSerializer


class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]

    def get_queryset(self):
        return get_projects_for_organization(
            organization_id=self.request.user.organization_id
        )

    def get_permissions(self):
        if self.request.method == "POST":
            return [
                IsAuthenticated(),
                IsOrganizationMember(),
                IsOrganizationAdmin(),
            ]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(
            organization=self.request.user.organization,
            owner=self.request.user,
        )


class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    http_method_names = ["get", "patch", "delete", "head", "options"]
    serializer_class = ProjectSerializer
    permission_classes = [
        IsAuthenticated,
        IsOrganizationMember,
        IsOrganizationAdmin,
    ]

    def get_queryset(self):
        return get_projects_for_organization(
            organization_id=self.request.user.organization_id
        )
