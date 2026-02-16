from django.shortcuts import render
from .serializers import (
    OrganizationSerializers,
    PracticeSerializers,
    PatientSerializers,
    ClaimSerializers,
    PaymentSerializers,
    ProceduresSerializers,
)
from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Organization, Practice, Patient, Claim,Procedures,Payment
from django.contrib.auth import get_user_model
User = get_user_model()

# Create your views here.


class OrganizationViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializers

    def get_serializer_context(self):
        return {"request": self.request}


class PracticeViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Practice.objects.all()
    serializer_class = PracticeSerializers

    def get_serializer_context(self):
        return {"request": self.request}


class PatientViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Patient.objects.all()
    serializer_class = PatientSerializers

    def get_serializer_context(self):
        return {"request": self.request}


class ClaimViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Claim.objects.all()
    serializer_class = ClaimSerializers

    def get_serializer_context(self):
        return {"request": self.request}


class PaymentViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializers

    def get_serializer_context(self):
        return {"request": self.request}


class ProceduresViewset(viewsets.ModelViewSet):
    permission_classes = [permissions.IsAdminUser]
    queryset = Procedures.objects.all()
    serializer_class = ProceduresSerializers

    def get_serializer_context(self):
        return {"request": self.request}


@api_view()
def review(request):
    return Response('Working On Feature')


# """
# SELECT * FROM PAYMENT INNER JOIN CLAIM INNER JOIN PATIENT INNER JOIN PRACTICE INNER JOIN ORGANIZATION
# """

# """
# payment.objects.all().select_related(Claim).select_related(patient).prefetch_related(Organization)
# """
