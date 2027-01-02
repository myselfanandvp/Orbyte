"""Knowledge source resource endpoints."""

from django.urls import path

from .views import KnowledgeSourceDetailView, KnowledgeSourceListCreateView

urlpatterns = [
    path(
        "sources/",
        KnowledgeSourceListCreateView.as_view(),
        name="knowledge-source-list-create",
    ),
    path(
        "sources/<int:pk>/",
        KnowledgeSourceDetailView.as_view(),
        name="knowledge-source-detail",
    ),
]
