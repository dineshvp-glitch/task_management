from django.urls import path

from . import views


urlpatterns = [

    path(
        "",
        views.sprint_list,
        name="sprint_list",
    ),

    path(
        "create/",
        views.create_sprint,
        name="create_sprint",
    ),

    path(
        "<int:pk>/",
        views.sprint_detail,
        name="sprint_detail",
    ),

    path(
        "<int:pk>/update/",
        views.sprint_update,
        name="sprint_update",
    ),

    path(
        "<int:pk>/delete/",
        views.sprint_delete,
        name="sprint_delete",
    ),

]