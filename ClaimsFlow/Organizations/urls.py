'''
    Organizations Urls
'''

from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import OrganizationViewset,PracticeViewset
router = DefaultRouter()
router.register('organization',OrganizationViewset,basename='organization')
router.register('practice',PracticeViewset,basename='practice')

urlpatterns = [
    path('',include(router.urls),name=''),
]
