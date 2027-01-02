from django.contrib import admin
from django.urls import include, path
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from config.api_docs import OpenAPISchemaView, SwaggerUIView


class HealthCheckView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({"status": "ok", "service": "orbyte-api"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/health/", HealthCheckView.as_view(), name="health-check"),
    path("api/v1/auth/", include("src.apps.accounts.urls")),
    path("api/v1/organizations/", include("src.apps.organizations.urls")),
    path("api/v1/directory/", include("src.apps.directory.urls")),
    path("api/v1/projects/", include("src.apps.projects.urls")),
    path("api/v1/knowledge/", include("src.apps.knowledge.urls")),
    path("api/v1/schema/", OpenAPISchemaView.as_view(), name="openapi-schema"),
    path("api/v1/docs/", SwaggerUIView.as_view(), name="swagger-ui"),
]
