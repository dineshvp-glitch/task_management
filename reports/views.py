from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import HttpResponse
from django.shortcuts import render
from openpyxl import Workbook
from django.http import HttpResponse
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from projects.models import Project
from tasks.models import Task


@login_required
def reports_dashboard(request):

    total_projects = Project.objects.count()

    active_projects = Project.objects.filter(
        status="ACTIVE"
    ).count()

    completed_projects = Project.objects.filter(
        status="COMPLETED"
    ).count()

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status="DONE"
    ).count()

    pending_tasks = Task.objects.exclude(
        status="DONE"
    ).count()

    overdue_tasks = Task.objects.filter(
        status__in=[
            "TODO",
            "IN_PROGRESS",
            "REVIEW",
            "BLOCKED",
        ]
    )

    priority_report = (
        Task.objects
        .values("priority")
        .annotate(total=Count("id"))
        .order_by("priority")
    )

    status_report = (
        Task.objects
        .values("status")
        .annotate(total=Count("id"))
        .order_by("status")
    )

    context = {

        "total_projects": total_projects,

        "active_projects": active_projects,

        "completed_projects": completed_projects,

        "total_tasks": total_tasks,

        "completed_tasks": completed_tasks,

        "pending_tasks": pending_tasks,

        "overdue_tasks": overdue_tasks,

        "priority_report": priority_report,

        "status_report": status_report,

    }

    return render(
        request,
        "reports/dashboard.html",
        context,
    )


@login_required
def export_tasks_pdf(request):

    response = HttpResponse(
        content_type="application/pdf"
    )

    response["Content-Disposition"] = (
        'attachment; filename="tasks_report.pdf"'
    )

    document = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "<b>Task Management System</b>",
            styles["Title"],
        )
    )

    elements.append(
        Paragraph(
            "Task Report",
            styles["Heading2"],
        )
    )

    elements.append(
        Spacer(1, 20)
    )

    data = [

        [
            "Task",
            "Project",
            "Priority",
            "Status",
            "Assignee",
        ]

    ]

    tasks = Task.objects.select_related(
        "project",
        "assignee",
    )

    for task in tasks:

        data.append([

            task.title,

            task.project.project_name,

            task.get_priority_display(),

            task.get_status_display(),

            str(task.assignee)
            if task.assignee
            else "-",

        ])

    table = Table(data)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),

            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),

            ("GRID", (0, 0), (-1, -1), 1, colors.grey),

            ("BACKGROUND", (0, 1), (-1, -1), colors.beige),

            ("BOTTOMPADDING", (0, 0), (-1, 0), 10),

        ])

    )

    elements.append(table)

    document.build(elements)

    return response
@login_required
def export_tasks_excel(request):

    workbook = Workbook()

    worksheet = workbook.active

    worksheet.title = "Tasks Report"

    worksheet.append([
        "Task",
        "Project",
        "Priority",
        "Status",
        "Assignee",
        "Start Date",
        "Due Date",
    ])

    tasks = Task.objects.select_related(
        "project",
        "assignee",
    )

    for task in tasks:

        worksheet.append([

            task.title,

            task.project.project_name,

            task.get_priority_display(),

            task.get_status_display(),

            str(task.assignee)
            if task.assignee
            else "",

            str(task.start_date),

            str(task.due_date),

        ])

    response = HttpResponse(

        content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"

    )

    response["Content-Disposition"] = (
        'attachment; filename="tasks_report.xlsx"'
    )

    workbook.save(response)

    return response