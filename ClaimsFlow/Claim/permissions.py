'''
    IsOwnerOnly
'''
from rest_framework import permissions

class IsOwnerOnly(permissions.BasePermission):
    '''
       Is Owner Only
    '''
    def has_object_permission(self, request, view, obj):
        if not request.user == obj.user:
            return False
        return True
