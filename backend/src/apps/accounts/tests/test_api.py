from django.test import TestCase
from rest_framework.test import APIClient

from src.apps.accounts.models import User
from src.apps.organizations.models import Organization


class CurrentUserApiTests(TestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="Northstar")
        self.user = User.objects.create_user(
            email="owner@northstar.example",
            password="StrongPassword123!",
            organization=self.organization,
            role=User.Role.ORG_ADMIN,
        )
        self.client = APIClient()
        self.client.force_authenticate(user=self.user)

    def test_current_user_rejects_fields_outside_profile_contract(self):
        response = self.client.patch(
            "/api/v1/auth/me/",
            {"email": "changed@northstar.example"},
            format="json",
        )

        self.assertEqual(response.status_code, 400)
        self.user.refresh_from_db()
        self.assertEqual(self.user.email, "owner@northstar.example")

    def test_current_user_accepts_partial_profile_updates(self):
        response = self.client.patch(
            "/api/v1/auth/me/",
            {"job_title": "Engineering Manager"},
            format="json",
        )

        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.assertEqual(self.user.job_title, "Engineering Manager")

    def test_login_does_not_accept_get(self):
        response = self.client.get("/api/v1/auth/login/")

        self.assertEqual(response.status_code, 405)
