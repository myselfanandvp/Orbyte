from django.test import TestCase
from rest_framework.test import APIClient

from src.apps.accounts.models import User
from src.apps.directory.models import EmployeeProfile
from src.apps.organizations.models import Organization


class EmployeeTenantIsolationTests(TestCase):
    def test_employee_list_never_returns_another_organizations_profiles(self):
        first_org = Organization.objects.create(name="Northstar")
        second_org = Organization.objects.create(name="Southstar")
        current_user = User.objects.create_user(
            email="owner@northstar.example",
            organization=first_org,
        )
        first_employee = User.objects.create_user(
            email="staff@northstar.example",
            organization=first_org,
        )
        second_employee = User.objects.create_user(
            email="staff@southstar.example",
            organization=second_org,
        )
        EmployeeProfile.objects.create(user=first_employee, organization=first_org)
        EmployeeProfile.objects.create(user=second_employee, organization=second_org)

        client = APIClient()
        client.force_authenticate(user=current_user)
        response = client.get("/api/v1/directory/employees/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["email"], first_employee.email)


class EmployeeHttpMethodTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Northstar")
        self.admin = User.objects.create_user(
            email="admin@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
            role=User.Role.ORG_ADMIN,
        )
        self.employee = User.objects.create_user(
            email="employee@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
        )
        self.profile = EmployeeProfile.objects.create(
            user=self.employee,
            organization=self.organization,
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.admin)

    def test_employee_detail_does_not_expose_put(self):
        response = self.client.put(
            f"/api/v1/directory/employees/{self.profile.pk}/",
            {"phone": "123456789"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_employee_collection_does_not_expose_patch(self):
        response = self.client.patch(
            "/api/v1/directory/employees/",
            {"phone": "123456789"},
            format="json",
        )

        self.assertEqual(response.status_code, 405)

    def test_employee_delete_deactivates_the_user(self):
        response = self.client.delete(
            f"/api/v1/directory/employees/{self.profile.pk}/"
        )

        self.assertEqual(response.status_code, 204)
        self.employee.refresh_from_db()
        self.assertFalse(self.employee.is_active)
        self.assertFalse(
            EmployeeProfile.objects.filter(pk=self.profile.pk).exists()
        )
