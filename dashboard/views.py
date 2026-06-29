import json

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.models import CustomUser
from projects.models import Project
from tasks.models import Task

# Remove this import if activitylog app is not installed yet
from activitylog.models import ActivityLog


@login_required
def dashboard(request):

    # ==========================
    # User Statistics
    # ==========================

    total_users = CustomUser.objects.count()

    # ==========================
    # Project Statistics
    # ==========================

    total_projects = Project.objects.count()

    planning_projects = Project.objects.filter(
        status="PLANNING"
    ).count()

    active_projects = Project.objects.filter(
        status="ACTIVE"
    ).count()

    completed_projects = Project.objects.filter(
        status="COMPLETED"
    ).count()

    on_hold_projects = Project.objects.filter(
        status="ON_HOLD"
    ).count()

    cancelled_projects = Project.objects.filter(
        status="CANCELLED"
    ).count()

    # ==========================
    # Task Statistics
    # ==========================

    total_tasks = Task.objects.count()

    todo_tasks = Task.objects.filter(
        status="TODO"
    ).count()

    in_progress_tasks = Task.objects.filter(
        status="IN_PROGRESS"
    ).count()

    review_tasks = Task.objects.filter(
        status="REVIEW"
    ).count()

    completed_tasks = Task.objects.filter(
        status="DONE"
    ).count()

    blocked_tasks = Task.objects.filter(
        status="BLOCKED"
    ).count()

    pending_tasks = (
        todo_tasks
        + in_progress_tasks
        + review_tasks
        + blocked_tasks
    )

    # ==========================
    # Priority Statistics
    # ==========================

    low_priority = Task.objects.filter(
        priority="LOW"
    ).count()

    medium_priority = Task.objects.filter(
        priority="MEDIUM"
    ).count()

    high_priority = Task.objects.filter(
        priority="HIGH"
    ).count()

    critical_priority = Task.objects.filter(
        priority="CRITICAL"
    ).count()

    # ==========================
    # Recent Records
    # ==========================

    recent_tasks = (
        Task.objects.select_related(
            "project",
            "assignee",
        )
        .order_by("-created_at")[:5]
    )

    recent_projects = (
        Project.objects
        .order_by("-created_at")[:5]
    )

    # Only use ActivityLog if the app is installed
    try:

        recent_activities = (
            ActivityLog.objects.select_related(
                "user"
            )
            .order_by("-created_at")[:10]
        )

    except Exception:

        recent_activities = []

    # ==========================
    # Context
    # ==========================

    context = {

        "total_users": total_users,

        "total_projects": total_projects,

        "planning_projects": planning_projects,

        "active_projects": active_projects,

        "completed_projects": completed_projects,

        "on_hold_projects": on_hold_projects,

        "cancelled_projects": cancelled_projects,

        "total_tasks": total_tasks,

        "completed_tasks": completed_tasks,

        "pending_tasks": pending_tasks,

        "todo_tasks": todo_tasks,

        "in_progress_tasks": in_progress_tasks,

        "review_tasks": review_tasks,

        "blocked_tasks": blocked_tasks,

        "low_priority": low_priority,

        "medium_priority": medium_priority,

        "high_priority": high_priority,

        "critical_priority": critical_priority,

        "recent_tasks": recent_tasks,

        "recent_projects": recent_projects,

        "recent_activities": recent_activities,

        "project_chart_data": json.dumps([
            planning_projects,
            active_projects,
            completed_projects,
            on_hold_projects,
            cancelled_projects,
        ]),

        "task_chart_data": json.dumps([
            todo_tasks,
            in_progress_tasks,
            review_tasks,
            completed_tasks,
            blocked_tasks,
        ]),

        "priority_chart_data": json.dumps([
            low_priority,
            medium_priority,
            high_priority,
            critical_priority,
        ]),

    }

    return render(
        request,
        "dashboard/dashboard.html",
        context,
    )