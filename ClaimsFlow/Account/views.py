'''
    Account View
'''
from django.core.exceptions import PermissionDenied
from rest_framework import generics
from .serializers import UserSerializer
from .permissions import IsAdminUserOrIsOrganizationAdmin
# Create your views here.

class SignUpView(generics.CreateAPIView):
    '''
        SignUp View
    '''
    permission_classes = [IsAdminUserOrIsOrganizationAdmin]
    serializer_class = UserSerializer

    def post(self, request, *args, **kwargs):
        if request.user.roll == 'OA':
            print("IN request.user.roll")
            if request.data['roll'] == 'OA':
                print("IN request.data['roll']")
                raise PermissionDenied('You must be staff to add Organization Admin')
        return super().post(request, *args, **kwargs)
