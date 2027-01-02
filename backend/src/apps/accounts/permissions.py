from rest_framework.permissions import BasePermission

class IsOrganizationMember(BasePermission):
    message = "An active organization membership is required."
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.organization_id and user.organization.is_active)

class IsOrganizationAdmin(BasePermission):
    message = "Organization administrator access is required."
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_org_admin)
