from django.urls import path

from . import views


app_name = "accounts"

urlpatterns = [
    path("login_view", views.login_view, name="login_view"),
    path("sign_up", views.sign_up, name="sign_up"),
    path("logout_view", views.logout_view, name="logout_view")
]