"""
Account Permissions
"""

from rest_framework import permissions
from rest_framework import exceptions

# REFACTOR: Shorten The Name Of Permission Class

class IsAdminUserOrIsOrganizationAdminAndReadOnly(permissions.BasePermission):
    """
    IsAdminUserOrIsOrganizationAdminAndReadOnly
    Only AdminUser Can Create Update Delete
    Organization Admin Can Only View The Organization
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            raise exceptions.PermissionDenied("You must be logged in.")
        if not request.user.is_superuser and request.user.roll != "OA":
            raise exceptions.PermissionDenied("You must be Admin for this operation")
        if (
            not request.user.is_superuser
            and request.user.roll == "OA"
            and request.method not in permissions.SAFE_METHODS
        ):
            raise exceptions.PermissionDenied("You must be Admin for this operation Safe Method")
        return True

# REFACTOR: Later Remove Nested If

class IsAdminUserOrIsOrganizationAdminOrReadOnly(permissions.BasePermission):
    """
    IsAdminUserOrIsOrganizationAdminOrReadOnly
    Admin User Or Organization Admin Can Do Create Update Delete Other Only View
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            raise exceptions.PermissionDenied("You must be logged in.")
        if (
            not request.user.is_superuser
            and request.user.roll == "PU"
            and request.method not in permissions.SAFE_METHODS
        ):
            raise exceptions.PermissionDenied("You must be Admin for this operation")
        return True

# TODO: Also Add Is Owner For Delet
