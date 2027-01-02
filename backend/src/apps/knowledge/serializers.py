from rest_framework import serializers
from .models import KnowledgeSource

class KnowledgeSourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = KnowledgeSource
        fields = ["id", "title", "description", "source_type", "visibility", "project", "status", "created_at", "updated_at"]
        read_only_fields = ["id", "status", "created_at", "updated_at"]
    def validate(self, attrs):
        request = self.context["request"]
        project = attrs.get("project", getattr(self.instance, "project", None))
        visibility = attrs.get("visibility", getattr(self.instance, "visibility", KnowledgeSource.Visibility.ORGANIZATION))
        if project and project.organization_id != request.user.organization_id:
            raise serializers.ValidationError({"project": "Project must belong to your organization."})
        if visibility == KnowledgeSource.Visibility.PROJECT and not project:
            raise serializers.ValidationError({"project": "A project is required for project-scoped knowledge."})
        return attrs
