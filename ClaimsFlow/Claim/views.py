'''
    Views.py
'''

from rest_framework import viewsets
from .serializers import ClaimSerializer,PaymentSerializer
from .models import Payment,Claim
from .permissions import IsOwnerOnly
# Create your views here.


class ClaimViewset(viewsets.ModelViewSet):
    '''
        ClaimViewset
    '''
    permission_classes = [IsOwnerOnly]
    def get_queryset(self):
        queryset = Claim.objects.filter(patient = self.request.user)
        return queryset
    serializer_class = ClaimSerializer

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context


class PaymentViewset(viewsets.ModelViewSet):
    '''
        PaymentViewset
    '''
    permission_classes = [IsOwnerOnly]
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    def get_serializer_context(self):
        context = super().get_serializer_context()
        context['request'] = self.request
        return context
