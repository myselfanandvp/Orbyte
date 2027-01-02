from django.test import TestCase
from rest_framework.test import APIClient

from src.apps.accounts.models import User
from src.apps.knowledge.models import KnowledgeSource
from src.apps.organizations.models import Organization
from src.apps.projects.models import Project


class KnowledgeSourceHttpMethodTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Northstar")
        self.user = User.objects.create_user(
            email="admin@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
            role=User.Role.ORG_ADMIN,
        )
        self.source = KnowledgeSource.objects.create(
            organization=self.organization,
            title="Engineering handbook",
            uploaded_by=self.user,
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_knowledge_source_detail_does_not_expose_put(self):
        response = self.client.put(
            f"/api/v1/knowledge/sources/{self.source.pk}/",
            {"title": "Updated handbook"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_knowledge_source_collection_does_not_expose_patch(self):
        response = self.client.patch(
            "/api/v1/knowledge/sources/",
            {"title": "Updated handbook"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_knowledge_source_list_is_scoped_to_the_current_organization(self):
        another_organization = Organization.objects.create(name="Southstar")
        another_user = User.objects.create_user(
            email="admin@southstar.example",
            organization=another_organization,
            role=User.Role.ORG_ADMIN,
        )
        KnowledgeSource.objects.create(
            organization=another_organization,
            title="External handbook",
            uploaded_by=another_user,
        )

        response = self.client.get("/api/v1/knowledge/sources/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_project_visibility_requires_membership_for_regular_employees(self):
        employee = User.objects.create_user(
            email="employee@northstar.example",
            organization=self.organization,
        )
        project = Project.objects.create(
            organization=self.organization,
            name="Member project",
            slug="member-project",
            owner=self.user,
        )
        project.members.add(employee)
        visible_source = KnowledgeSource.objects.create(
            organization=self.organization,
            project=project,
            title="Member-only source",
            visibility=KnowledgeSource.Visibility.PROJECT,
            uploaded_by=self.user,
        )

        hidden_project = Project.objects.create(
            organization=self.organization,
            name="Private project",
            slug="private-project",
            owner=self.user,
        )
        KnowledgeSource.objects.create(
            organization=self.organization,
            project=hidden_project,
            title="Private source",
            visibility=KnowledgeSource.Visibility.PROJECT,
            uploaded_by=self.user,
        )

        self.client.force_authenticate(user=employee)
        response = self.client.get("/api/v1/knowledge/sources/")

        returned_ids = {item["id"] for item in response.data["results"]}
        self.assertEqual(response.status_code, 200)
        self.assertIn(visible_source.pk, returned_ids)
        self.assertNotIn(
            KnowledgeSource.objects.get(title="Private source").pk,
            returned_ids,
        )
