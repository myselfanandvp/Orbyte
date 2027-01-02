from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember
from .models import KnowledgeSource
from .serializers import KnowledgeSourceSerializer

class KnowledgeSourceListCreateView(generics.ListCreateAPIView):
    serializer_class = KnowledgeSourceSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]
    def get_queryset(self):
        user = self.request.user
        queryset = KnowledgeSource.objects.filter(organization_id=user.organization_id)
        if user.role not in {user.Role.ORG_ADMIN, user.Role.HR, user.Role.MANAGER, user.Role.PLATFORM_ADMIN}:
            queryset = queryset.filter(
                Q(visibility=KnowledgeSource.Visibility.ORGANIZATION)
                | Q(project__members=user)
                | Q(project__owner=user)
            )
        return queryset.select_related("project", "uploaded_by").distinct()
    def get_permissions(self):
        if self.request.method == "POST":
            return [IsAuthenticated(), IsOrganizationMember(), IsOrganizationAdmin()]
        return super().get_permissions()
    def perform_create(self, serializer):
        serializer.save(organization=self.request.user.organization, uploaded_by=self.request.user)

class KnowledgeSourceDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = KnowledgeSourceSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember, IsOrganizationAdmin]
    def get_queryset(self):
        return KnowledgeSource.objects.filter(organization_id=self.request.user.organization_id).select_related("project", "uploaded_by")
