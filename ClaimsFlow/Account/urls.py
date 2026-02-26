'''
    Account Urls
'''
from django.urls import path
from rest_framework_simplejwt import views
from .views import SignUpView

urlpatterns = [
    path('',SignUpView.as_view(),name='signup'),
    path('token/',views.TokenObtainPairView.as_view(),name = 'token_obtain_pair'),
    path('token/refresh/',views.TokenRefreshView.as_view(),name = 'token_refresh'),
    path('token/verify/',views.TokenVerifyView.as_view(),name = 'token_verify'),
    path('token/blacklist/',views.TokenBlacklistView.as_view(),name = 'token_blacklist'),
]
