'''
    Report Permissions
'''

from rest_framework import permissions
from django.core.exceptions import PermissionDenied

class IsOrgAdmin(permissions.BasePermission):
    '''
        Only Organization Admin Can Able To View Monthly Report
    '''
    def has_permission(self, request, view):
        if not request.user.roll == 'OA':
            raise PermissionDenied("You Don't Have Permissions")
        return True
