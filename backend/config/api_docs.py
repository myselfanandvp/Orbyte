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
    "/api/v1/schema/",
    "/api/v1/docs/",
    "/api/v1/auth/csrf/",
    "/api/v1/auth/register/",
    "/api/v1/auth/login/",
    "/api/v1/auth/refresh/",
    "/api/v1/auth/logout/",
}

API_TAG_DESCRIPTIONS = {
    "System": "Health checks and system-level endpoints.",
    "Accounts": "Authentication, session lifecycle and user account endpoints.",
    "Organizations": "Organization and department management.",
    "Directory": "Employee directory management.",
    "Projects": "Project management.",
    "Knowledge": "Knowledge source management.",
}

API_APP_TAGS = (
    ("/api/v1/health/", "System"),
    ("/api/v1/auth/", "Accounts"),
    ("/api/v1/organizations/", "Organizations"),
    ("/api/v1/directory/", "Directory"),
    ("/api/v1/projects/", "Projects"),
    ("/api/v1/knowledge/", "Knowledge"),
)

HTTP_METHODS = {"get", "post", "put", "patch", "delete", "options", "head"}


def get_operation_tag(path: str) -> str:
    """Resolve an endpoint's OpenAPI tag from its owning Django app."""
    for prefix, tag in API_APP_TAGS:
        if path.startswith(prefix):
            return tag
    return "System"


class OrbyteSchemaGenerator(SchemaGenerator):
    """Add cookie authentication and Django-app tags to the OpenAPI schema."""

    def get_schema(self, request=None, public=False):
        schema = super().get_schema(request=request, public=public)
        if schema is None:
            return None

        security_schemes = schema.setdefault("components", {}).setdefault(
            "securitySchemes", {}
        )
        security_schemes["cookieAuth"] = {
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
