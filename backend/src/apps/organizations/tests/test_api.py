from django.test import TestCase
from rest_framework.test import APIClient

from src.apps.accounts.models import User

from ..models import Department, Organization


class DepartmentHttpMethodTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Northstar")
        self.user = User.objects.create_user(
            email="admin@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
            role=User.Role.ORG_ADMIN,
        )
        self.department = Department.objects.create(
            organization=self.organization,
            name="Engineering",
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_department_detail_does_not_expose_put(self):
        response = self.client.put(
            f"/api/v1/organizations/departments/{self.department.pk}/",
            {"name": "Platform"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_department_collection_does_not_expose_patch(self):
        response = self.client.patch(
            "/api/v1/organizations/departments/",
            {"name": "Platform"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_department_list_is_scoped_to_the_current_organization(self):
        another_organization = Organization.objects.create(name="Southstar")
        Department.objects.create(
            organization=another_organization,
            name="Finance",
        )

        response = self.client.get("/api/v1/organizations/departments/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
