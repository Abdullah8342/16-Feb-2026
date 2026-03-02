'''
    Permissions.py
'''

from rest_framework import permissions
from rest_framework.exceptions import PermissionDenied


class IsAdminOrIsOrgAdminOrIsPatientReadOnly(permissions.BasePermission):
    """
    Is Admin (Full Access)
    Or
    Is Organization Admin (List Patient, Add Patient, Remove Patient, Update Patient)
    Or
    Is Patient Operations (Read Only)
    """

    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            print("request.user.is_authenticated")
            raise PermissionDenied("Not LogedIn User")
        if (
            not request.user.is_superuser and
            not request.user.roll == "OA"
            and request.method not in permissions.SAFE_METHODS
        ):
            print(
                "request.user.roll == OA and request.method not in permissions.SAFE_METHODS"
            )
            raise PermissionDenied("You Don't Have Permissions")
        return True
