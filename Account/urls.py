from django.urls import path
from . import views

urlpatterns = [
    path("signup/",views.SignuoView.as_view()),
    path("login/",views.LoginView.as_view()),
    path("logout/",views.LogoutView.as_view()),
]
