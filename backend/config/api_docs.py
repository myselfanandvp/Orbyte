from django.conf import settings
from django.template.loader import render_to_string
from rest_framework.permissions import IsAuthenticated
from rest_framework.renderers import StaticHTMLRenderer
from rest_framework.response import Response
from rest_framework.schemas.openapi import SchemaGenerator
from rest_framework.views import APIView

from src.apps.accounts.authentication import CookieJWTAuthentication


PUBLIC_PATHS = {
    "/api/v1/health/",
    "/api/v1/auth/csrf/",
    "/api/v1/auth/register/",
    "/api/v1/auth/login/",
    "/api/v1/auth/refresh/",
    "/api/v1/auth/logout/",
}


class OrbyteSchemaGenerator(SchemaGenerator):
    """Add Orbyte's HttpOnly cookie authentication to the generated OpenAPI schema."""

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

        for path, path_item in schema.get("paths", {}).items():
            if path in PUBLIC_PATHS:
                continue
            for operation in path_item.values():
                if isinstance(operation, dict):
                    operation["security"] = [{"cookieAuth": []}]

        return schema


class OpenAPISchemaView(APIView):
    """Return OpenAPI schema to authenticated users."""

    authentication_classes = [CookieJWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        generator = OrbyteSchemaGenerator(
            title="Orbyte API",
            description="Organization-scoped Orbyte backend API.",
            version="1.0.0",
        )
        return Response(generator.get_schema(request=request, public=True))


class SwaggerUIView(APIView):
    """Serve Swagger UI to authenticated users."""

    authentication_classes = [CookieJWTAuthentication]
    permission_classes = [IsAuthenticated]
    renderer_classes = [StaticHTMLRenderer]

    def get(self, request):
        return Response(render_to_string("swagger-ui.html"))
