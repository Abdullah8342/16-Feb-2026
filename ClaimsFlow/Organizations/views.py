"""
Organizations View
"""

from django.conf import settings
from rest_framework import viewsets
from .serializers import OrganizationSerializers, PracticeSerializers
from .models import Organization, Practice
from .permissions import (
    IsAdminUserOrIsOrganizationAdminAndReadOnly,
    IsAdminUserOrIsOrganizationAdminOrReadOnly,
)

# Create your views here.
User = settings.AUTH_USER_MODEL


class OrganizationViewset(viewsets.ModelViewSet):
    """
    Organization Viewset
    """

    permission_classes = [IsAdminUserOrIsOrganizationAdminAndReadOnly]
    def get_queryset(self):
        queryset = Organization.objects.filter(organization_admin = self.request.user)
        return queryset

    serializer_class = OrganizationSerializers



class PracticeViewset(viewsets.ModelViewSet):
    """
    Practice Viewset
    """

    permission_classes = [IsAdminUserOrIsOrganizationAdminOrReadOnly]
    def get_queryset(self):
        return Practice.objects.filter(organization = self.request.user.organizations)
    serializer_class = PracticeSerializers

# REFACTOR: QuerySet
