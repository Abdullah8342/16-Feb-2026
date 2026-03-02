"""
Organizations View
"""

from django.conf import settings
from rest_framework import viewsets,permissions
from .serializers import (
    OrganizationSerializers,
    PracticeSerializers,
    ProcedureSerializer,
    PracticeProceduresSerializers,
)
from .models import Organization, Practice,PracticeProcedures,Procedure
from .permissions import (
    IsAdminUserOrIsOrganizationAdminAndReadOnly,
    IsAdminUserOrIsOrganizationAdminOrReadOnly,
)

# Create your views here.
User = settings.AUTH_USER_MODEL


class ProcedureViewset(viewsets.ModelViewSet):
    '''
        Only Admin Can Add Procedure
    '''
    permission_classes = [permissions.IsAdminUser]
    queryset = Procedure.objects.all()
    serializer_class = ProcedureSerializer


class OrganizationViewset(viewsets.ModelViewSet):
    """
    Organization Viewset
    """

    permission_classes = [IsAdminUserOrIsOrganizationAdminAndReadOnly]

    def get_queryset(self):
        if self.request.user.is_superuser:
            print(self.request.user.is_superuser)
            queryset = Organization.objects.all()
        else:
            print("Else")
            print(self.request.user.id)
            queryset = Organization.objects.filter(
                organization_admin=self.request.user.id
            )
            print(queryset)
        print(queryset)
        return queryset

    serializer_class = OrganizationSerializers


class PracticeViewset(viewsets.ModelViewSet):
    """
    Practice Viewset
    """

    permission_classes = [IsAdminUserOrIsOrganizationAdminOrReadOnly]

    def get_queryset(self):
        return Practice.objects.all()

    serializer_class = PracticeSerializers


# REFACTOR: QuerySet


class PracticeProceduresViewset(viewsets.ModelViewSet):
    permission_classes = [IsAdminUserOrIsOrganizationAdminOrReadOnly]
    def get_queryset(self):
        return PracticeProcedures.objects.all()
    serializer_class = PracticeProceduresSerializers
