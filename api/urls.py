from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from . import views

urlpatterns = [

    # ==========================
    # Authentication APIs
    # ==========================

    path(
        "register/",
        views.RegisterAPIView.as_view(),
        name="api_register",
    ),

    path(
        "token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair",
    ),

    path(
        "token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),

    path(
        "profile/",
        views.ProfileAPIView.as_view(),
        name="api_profile",
    ),

    # ==========================
    # Project APIs
    # ==========================

    path(
        "projects/",
        views.ProjectListCreateAPIView.as_view(),
        name="api_projects",
    ),

    path(
        "projects/<int:pk>/",
        views.ProjectRetrieveUpdateDestroyAPIView.as_view(),
        name="api_project_detail",
    ),

    # ==========================
    # Task APIs
    # ==========================

    path(
        "tasks/",
        views.TaskListCreateAPIView.as_view(),
        name="api_tasks",
    ),

    path(
        "tasks/<int:pk>/",
        views.TaskRetrieveUpdateDestroyAPIView.as_view(),
        name="api_task_detail",
    ),

]