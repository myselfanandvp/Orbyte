from django.utils.text import slugify
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember
from .models import Project
from .serializers import ProjectSerializer

class ProjectListCreateView(generics.ListCreateAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]
    def get_queryset(self):
        return Project.objects.filter(organization_id=self.request.user.organization_id).select_related("owner").prefetch_related("members")
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsOrganizationMember(), IsOrganizationAdmin()]
        return super().get_permissions()
    def perform_create(self, serializer):
        name = serializer.validated_data["name"]
        slug = serializer.validated_data.get("slug") or slugify(name)
        serializer.save(organization=self.request.user.organization, owner=self.request.user, slug=slug)

class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember, IsOrganizationAdmin]
    def get_queryset(self):
        return Project.objects.filter(organization_id=self.request.user.organization_id).select_related("owner").prefetch_related("members")
