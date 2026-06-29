from django.urls import path

from . import views

urlpatterns = [

    path("", views.login_view, name="home"),

    path("register/", views.register, name="register"),

    path("login/", views.login_view, name="login"),

    path("logout/", views.logout_view, name="logout"),

    path("profile/", views.profile, name="profile"),

    # ==========================
    # User Management
    # ==========================

    path(
        "users/",
        views.user_list,
        name="user_list",
    ),

    path(
        "users/create/",
        views.user_create,
        name="user_create",
    ),

    path(
        "users/<int:pk>/edit/",
        views.user_update,
        name="user_update",
    ),

    path(
        "users/<int:pk>/delete/",
        views.user_delete,
        name="user_delete",
    ),

]