'''
    Patient Urls.py
'''

from django.urls import path,include
from rest_framework.routers import DefaultRouter

from .views import PatientViewset

router = DefaultRouter()
router.register('patient',PatientViewset,basename='patient')

urlpatterns = [
    path('',include(router.urls)),
]
