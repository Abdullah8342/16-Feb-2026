from django.urls import path
from .views import MonthlyReport

urlpatterns = [
    path('report/',MonthlyReport.as_view(),name='report'),
]
