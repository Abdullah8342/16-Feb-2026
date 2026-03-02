"""
Organizations Urls
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    OrganizationViewset,
    PracticeViewset,
    PracticeProceduresViewset,
    ProcedureViewset,
)

router = DefaultRouter()
router.register("organization", OrganizationViewset, basename="organization")
router.register("practice", PracticeViewset, basename="practice")
router.register(
    "practiceprocedures", PracticeProceduresViewset, basename="practice-procedures"
)
router.register("procedure", ProcedureViewset, "procedure")

urlpatterns = [
    path("", include(router.urls), name=""),
]
