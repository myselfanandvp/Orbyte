"""URL configuration for Orbyte."""

from django.http import JsonResponse
from django.urls import path


def health_check(_request) -> JsonResponse:
    """Expose a lightweight liveness endpoint for local development."""
    return JsonResponse({"status": "ok", "service": "orbyte-api"})


urlpatterns = [path("api/v1/health/", health_check, name="health-check")]
