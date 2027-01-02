from django.utils.text import slugify
from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    slug = serializers.SlugField(max_length=200, required=False, allow_blank=True)
    class Meta:
        model = Project
        fields = ["id", "name", "slug", "description", "status", "owner", "members", "created_at", "updated_at"]
        read_only_fields = ["id", "owner", "created_at", "updated_at"]
    def validate(self, attrs):
        name = attrs.get("name", getattr(self.instance, "name", ""))
        if "slug" in attrs and attrs["slug"]:
            slug = attrs["slug"]
        elif self.instance and "name" not in attrs:
            slug = self.instance.slug
        else:
            slug = slugify(name) or "project"
        queryset = Project.objects.filter(organization_id=self.context["request"].user.organization_id, slug=slug)
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError({"slug": "A project with this slug already exists in your organization."})
        attrs["slug"] = slug
        return attrs
    def validate_members(self, users):
        if any(user.organization_id != self.context["request"].user.organization_id for user in users):
            raise serializers.ValidationError("All project members must belong to your organization.")
        return users
