from rest_framework.permissions import BasePermission


class IsAdminRole(BasePermission):
    """Allows access only to users with the Admin role."""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_admin


class IsMemberRole(BasePermission):
    """Allows access only to users with the Member role."""
    def has_permission(self, request, view):
        return request.user.is_authenticated and not request.user.is_admin
