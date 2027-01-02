from django.test import TestCase
from rest_framework.test import APIClient

from src.apps.accounts.models import User
from src.apps.organizations.models import Organization

from ..models import Project


class ProjectHttpMethodTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Northstar")
        self.user = User.objects.create_user(
            email="admin@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
            role=User.Role.ORG_ADMIN,
        )
        self.project = Project.objects.create(
            organization=self.organization,
            name="Orbyte",
            slug="orbyte",
            owner=self.user,
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_project_detail_does_not_expose_put(self):
        response = self.client.put(
            f"/api/v1/projects/{self.project.pk}/",
            {"name": "Orbyte Platform"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_project_collection_does_not_expose_patch(self):
        response = self.client.patch(
            "/api/v1/projects/",
            {"name": "Orbyte Platform"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_project_list_is_scoped_to_the_current_organization(self):
        another_organization = Organization.objects.create(name="Southstar")
        another_owner = User.objects.create_user(
            email="admin@southstar.example",
            organization=another_organization,
            role=User.Role.ORG_ADMIN,
        )
        Project.objects.create(
            organization=another_organization,
            name="External project",
            slug="external-project",
            owner=another_owner,
        )

        response = self.client.get("/api/v1/projects/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
