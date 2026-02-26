"""
Account Permissions
"""

from rest_framework import permissions


class IsAdminUserOrIsOrganizationAdmin(permissions.IsAuthenticated):
    """
    IsAdminUserOrIsOrganizationAdmin
    """

    def has_permission(self, request, view):
        if super().has_permission(request, view) and bool(
            request.user.roll == "OA" or request.user.is_superuser
        ):
            return True
        return False
