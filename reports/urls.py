from django.urls import path

from . import views

urlpatterns = [

    path(
        "",
        views.reports_dashboard,
        name="reports_dashboard",
    ),

    path(
        "export/tasks/pdf/",
        views.export_tasks_pdf,
        name="export_tasks_pdf",
    ),

    path(
        "export/tasks/excel/",
        views.export_tasks_excel,
        name="export_tasks_excel",
    ),

]