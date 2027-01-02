"""URL composition for the public v1 API.

Domain endpoints remain owned by their respective Django applications.
This module only composes those routes into the versioned API namespace.
"""

from django.urls import include, path

from config.api.v1.views import HealthCheckView
from config.api_docs import OpenAPISchemaView, SwaggerUIView

urlpatterns = [
    # Service and API documentation
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("schema/", OpenAPISchemaView.as_view(), name="openapi-schema"),
    path("docs/", SwaggerUIView.as_view(), name="swagger-ui"),

    # Domain resources
    path("auth/", include("src.apps.accounts.urls")),
    path("organizations/", include("src.apps.organizations.urls")),
    path("directory/", include("src.apps.directory.urls")),
    path("projects/", include("src.apps.projects.urls")),
    path("knowledge/", include("src.apps.knowledge.urls")),
]
