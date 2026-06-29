from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.project_list,
        name="project_list",
    ),

    path(
        "create/",
        views.create_project,
        name="create_project",
    ),

    path(
        "<int:pk>/",
        views.project_detail,
        name="project_detail",
    ),

    path(
        "<int:pk>/update/",
        views.project_update,
        name="project_update",
    ),

    path(
        "<int:pk>/delete/",
        views.project_delete,
        name="project_delete",
    ),
]