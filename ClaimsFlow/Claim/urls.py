from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import PaymentViewset,ClaimViewset

router = DefaultRouter()
router.register('payment',PaymentViewset,'payment')
router.register('claim',ClaimViewset,'claim')

urlpatterns = [
    path('',include(router.urls))
]
