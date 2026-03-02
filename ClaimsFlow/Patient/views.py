"""
Patient Views.py
"""
from django.shortcuts import get_object_or_404
from rest_framework import viewsets
from .serializers import PatientSerializers
from .models import Patient
from .permissions import IsAdminOrIsOrgAdminOrIsPatientReadOnly

# Create your views here.


class PatientViewset(viewsets.ModelViewSet):
    """
    Patient Viewset
    """

    permission_classes = [IsAdminOrIsOrgAdminOrIsPatientReadOnly]

    def get_queryset(self):
        if self.request.user.is_superuser:
            queryset = Patient.objects.all()
            return queryset
        if self.request.user.roll == "OA":
            queryset = Patient.objects.filter(
                practice__organization__organization_admin=self.request.user
            )
            return queryset
        if self.request.user.roll == 'PU':
            queryset = Patient.objects.filter(user = self.request.user)
            return queryset

    serializer_class = PatientSerializers
