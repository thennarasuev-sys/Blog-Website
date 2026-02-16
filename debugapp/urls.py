from django.urls import path
from . import views
handler404 = "myproject.views.custom_page_not_found"

urlpatterns = [
    path("", views.index, name="index"),
    path("path/post/<int:post_id>/", views.detail, name="detail"),
    path("contact", views.contact_view, name="contact"),
    path("about", views.about_view, name="about"),
    path("register", views.register, name="register"),   # FIXED
    path("login", views.login, name="login"),           # FIXED
    path("dashboard", views.dashboard, name="dashboard"),
    path("logout", views.logout, name="logout"),
    path("forgot_password", views.forgot_password, name="forgot_password"),
    path("reset_password/<uidb64>/<token>", views.reset_password, name="reset_password"),
]




