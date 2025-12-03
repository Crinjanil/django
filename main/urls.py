from django.urls import path
from main import views

urlpatterns = [
    path("", views.index, name="index"),
    path("logout/", views.logout_view, name="logout"),
    path("login/", views.login_view, name="login"),
    path("auth/", views.auth_view, name="auth"),
]
