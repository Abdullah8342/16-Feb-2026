from django.urls import path, include
from rest_framework.routers import SimpleRouter
from .views import (
    OrganizationViewset,
    PracticeViewset,
    PatientViewset,
    ClaimViewset,
    ProceduresViewset,
    PaymentViewset,
)

router = SimpleRouter()
router.register("organization", OrganizationViewset)
router.register("practices", PracticeViewset)
router.register("patients", PatientViewset)
router.register("claims", ClaimViewset)
router.register("procedures", ProceduresViewset)
router.register("payments", PaymentViewset)

urlpatterns = [
    path("", include(router.urls)),
    path("reports/monthly-revenue/",name=""),
]
