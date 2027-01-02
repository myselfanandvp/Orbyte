from django.conf import settings
from django.db import models
from src.apps.organizations.models import Organization
from src.apps.projects.models import Project


class KnowledgeSource(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PROCESSING = "processing", "Processing"
        READY = "ready", "Ready"
        FAILED = "failed", "Failed"

    class Visibility(models.TextChoices):
        ORGANIZATION = "organization", "Organization"
        PROJECT = "project", "Project"

    organization = models.ForeignKey(
        Organization, on_delete=models.CASCADE, related_name="knowledge_sources"
    )
    project = models.ForeignKey(
        Project, null=True, blank=True, on_delete=models.CASCADE, related_name="knowledge_sources"
    )
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    source_type = models.CharField(max_length=40, default="document")
    visibility = models.CharField(
        max_length=20, choices=Visibility.choices, default=Visibility.ORGANIZATION
    )
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.PENDING)
    storage_key = models.CharField(max_length=500, blank=True)
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="knowledge_sources"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [models.Index(fields=["organization", "visibility", "status"])]

    def __str__(self):
        return self.title
