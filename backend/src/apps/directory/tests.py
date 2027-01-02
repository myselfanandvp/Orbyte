from django.test import TestCase
from rest_framework.test import APIClient
from src.apps.accounts.models import User
from src.apps.directory.models import EmployeeProfile
from src.apps.organizations.models import Organization

class EmployeeTenantIsolationTests(TestCase):
    def test_employee_list_never_returns_another_organizations_profiles(self):
        first_org = Organization.objects.create(name="Northstar")
        second_org = Organization.objects.create(name="Southstar")
        current_user = User.objects.create_user(email="owner@northstar.example", organization=first_org)
        first_employee = User.objects.create_user(email="staff@northstar.example", organization=first_org)
        second_employee = User.objects.create_user(email="staff@southstar.example", organization=second_org)
        EmployeeProfile.objects.create(user=first_employee, organization=first_org)
        EmployeeProfile.objects.create(user=second_employee, organization=second_org)

        client = APIClient()
        client.force_authenticate(user=current_user)
        response = client.get("/api/v1/directory/employees/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["email"], first_employee.email)
