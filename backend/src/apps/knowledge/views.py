from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from src.apps.accounts.permissions import IsOrganizationAdmin, IsOrganizationMember

from .selectors import get_knowledge_sources_for_user
from .serializers import KnowledgeSourceSerializer


class KnowledgeSourceListCreateView(generics.ListCreateAPIView):
    serializer_class = KnowledgeSourceSerializer
    permission_classes = [IsAuthenticated, IsOrganizationMember]

    def get_queryset(self):
        return get_knowledge_sources_for_user(user=self.request.user)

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
            uploaded_by=self.request.user,
        )


class KnowledgeSourceDetailView(generics.RetrieveUpdateDestroyAPIView):
    http_method_names = ["get", "patch", "delete", "head", "options"]
    serializer_class = KnowledgeSourceSerializer
    permission_classes = [
        IsAuthenticated,
        IsOrganizationMember,
        IsOrganizationAdmin,
    ]

    def get_queryset(self):
        return get_knowledge_sources_for_user(user=self.request.user)
