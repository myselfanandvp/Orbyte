"""OpenAPI schema generation and Swagger UI views."""

from django.conf import settings
from django.template.loader import render_to_string
from rest_framework.permissions import AllowAny
from rest_framework.renderers import StaticHTMLRenderer
from rest_framework.response import Response
from rest_framework.schemas.openapi import SchemaGenerator
from rest_framework.views import APIView


PUBLIC_PATHS = {
    "/api/v1/health/",
    "/api/v1/auth/csrf/",
    "/api/v1/auth/register/",
    "/api/v1/auth/login/",
    "/api/v1/auth/refresh/",
    "/api/v1/auth/logout/",
}

API_TAG_DESCRIPTIONS = {
    "Service": "Service health and operational endpoints.",
    "Authentication": "Registration, login, logout, CSRF and token lifecycle.",
    "User": "The authenticated user's profile and account information.",
    "Organization": "The current organization and its settings.",
    "Department": "Organization department management.",
    "Employee": "Organization employee directory management.",
    "Project": "Project lifecycle and membership management.",
    "Knowledge Source": "Knowledge source metadata and access management.",
}

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "options", "head"}


def get_operation_tag(path):
    """Return the resource tag for an API path."""
    if path == "/api/v1/health/":
        return "Service"
    if path == "/api/v1/auth/me/":
        return "User"
    if path.startswith("/api/v1/auth/"):
        return "Authentication"
    if path == "/api/v1/organizations/me/":
        return "Organization"
    if "/departments/" in path:
        return "Department"
    if path.startswith("/api/v1/organizations/"):
        return "Organization"
    if "/employees/" in path:
        return "Employee"
    if path.startswith("/api/v1/directory/"):
        return "Employee"
    if path.startswith("/api/v1/projects/"):
        return "Project"
    if path.startswith("/api/v1/knowledge/"):
        return "Knowledge Source"
    return "Other"


class OrbyteSchemaGenerator(SchemaGenerator):
    """Add cookie authentication and resource tags to the OpenAPI schema."""

    def get_schema(self, request=None, public=False):
        schema = super().get_schema(request=request, public=public)
        if schema is None:
            return None

        components = schema.setdefault("components", {})
        components.setdefault("securitySchemes", {})["cookieAuth"] = {
            "type": "apiKey",
            "in": "cookie",
            "name": settings.JWT_ACCESS_COOKIE,
            "description": (
                "Orbyte access JWT. Obtain it through the login endpoint. "
                "The browser sends this HttpOnly cookie automatically."
            ),
        }
        schema["tags"] = [
            {"name": name, "description": description}
            for name, description in API_TAG_DESCRIPTIONS.items()
        ]

        for path, path_item in schema.get("paths", {}).items():
            tag = get_operation_tag(path)
            for method, operation in path_item.items():
                if method.lower() not in HTTP_METHODS or not isinstance(operation, dict):
                    continue

                operation["tags"] = [tag]
                if path not in PUBLIC_PATHS:
                    operation["security"] = [{"cookieAuth": []}]

        return schema


class OpenAPISchemaView(APIView):
    """Return the OpenAPI schema without requiring an authenticated session."""

    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        generator = OrbyteSchemaGenerator(
            title="Orbyte API",
            description="Organization-scoped Orbyte backend API.",
            version="1.0.0",
        )
        return Response(generator.get_schema(request=request, public=True))


class SwaggerUIView(APIView):
    """Serve Swagger UI without requiring an authenticated session."""

    authentication_classes = []
    permission_classes = [AllowAny]
    renderer_classes = [StaticHTMLRenderer]

    def get(self, request):
        return Response(render_to_string("swagger-ui.html"))
