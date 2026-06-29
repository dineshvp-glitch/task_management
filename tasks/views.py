from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from activitylog.models import ActivityLog
from accounts.decorators import role_required
from notifications.models import Notification

from .forms import AttachmentForm, CommentForm, TaskForm
from .models import Attachment, Comment, Task


@login_required
def task_list(request):

    if request.user.role == "EMPLOYEE":

        tasks = Task.objects.filter(
            assignee=request.user
        )

    else:

        tasks = Task.objects.all()

    tasks = tasks.select_related(
        "project",
        "assignee",
        "dependency",
    ).order_by("-created_at")

    search = request.GET.get("search", "")

    status = request.GET.get("status", "")

    priority = request.GET.get("priority", "")

    if search:

        tasks = tasks.filter(

            Q(title__icontains=search)

            | Q(description__icontains=search)

            | Q(project__project_name__icontains=search)

        )

    if status:

        tasks = tasks.filter(status=status)

    if priority:

        tasks = tasks.filter(priority=priority)

    paginator = Paginator(tasks, 8)

    page_obj = paginator.get_page(
        request.GET.get("page")
    )

    return render(

        request,

        "tasks/task_list.html",

        {

            "tasks": page_obj,

            "page_obj": page_obj,

            "search": search,

            "status": status,

            "priority": priority,

        },

    )


@login_required
@role_required(["ADMIN", "MANAGER"])
def create_task(request):

    if request.method == "POST":

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save()

            ActivityLog.objects.create(
                user=request.user,
                action="TASK_CREATED",
                description=f'Created task "{task.title}" in project "{task.project}".'
            )

            if task.assignee:

                Notification.objects.create(

                    recipient=task.assignee,

                    title="New Task Assigned",

                    message=f'You have been assigned "{task.title}".',

                    notification_type="TASK_ASSIGNED",

                )

            messages.success(

                request,

                "Task created successfully."

            )

            return redirect("task_list")

    else:

        form = TaskForm()

    return render(

        request,

        "tasks/task_form.html",

        {

            "form": form,

            "title": "Create Task",

        },

    )


@login_required
def task_detail(request, pk):

    task = get_object_or_404(

        Task.objects.select_related(

            "project",

            "assignee",

            "dependency",

        ),

        pk=pk,

    )

    if (

        request.user.role == "EMPLOYEE"

        and task.assignee != request.user

    ):

        messages.error(

            request,

            "You cannot view this task."

        )

        return redirect("task_list")

    comments = task.comments.select_related(

        "user"

    ).order_by(

        "-created_at"

    )

    attachments = task.attachments.order_by(

        "-uploaded_at"

    )

    comment_form = CommentForm()

    attachment_form = AttachmentForm()

    if request.method == "POST":

        if "add_comment" in request.POST:

            comment_form = CommentForm(request.POST)

            if comment_form.is_valid():

                comment = comment_form.save(commit=False)

                comment.task = task

                comment.user = request.user

                comment.save()

                ActivityLog.objects.create(
                    user=request.user,
                    action="COMMENT_ADDED",
                    description=f'Added a comment to "{task.title}".'
                )

                if (

                    task.assignee

                    and task.assignee != request.user

                ):

                    Notification.objects.create(

                        recipient=task.assignee,

                        title="New Comment",

                        message=f'{request.user.full_name} commented on "{task.title}".',

                        notification_type="COMMENT_ADDED",

                    )

                messages.success(

                    request,

                    "Comment added successfully."

                )

                return redirect(

                    "task_detail",

                    pk=task.pk,

                )

        elif "upload_file" in request.POST:

            attachment_form = AttachmentForm(

                request.POST,

                request.FILES,

            )

            if attachment_form.is_valid():

                attachment = attachment_form.save(commit=False)

                attachment.task = task

                attachment.uploaded_by = request.user

                attachment.save()

                ActivityLog.objects.create(
                    user=request.user,
                    action="FILE_UPLOADED",
                    description=f'Uploaded "{attachment.file.name}" to "{task.title}".'
                )

                messages.success(

                    request,

                    "Attachment uploaded successfully."

                )

                return redirect(

                    "task_detail",

                    pk=task.pk,

                )

    return render(

        request,

        "tasks/task_detail.html",

        {

            "task": task,

            "comments": comments,

            "attachments": attachments,

            "comment_form": comment_form,

            "attachment_form": attachment_form,

        },

    )

@login_required
def task_update(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
    )

    # ==========================
    # Permission Check
    # ==========================

    if request.user.role == "EMPLOYEE":

        if task.assignee != request.user:

            messages.error(
                request,
                "You can update only your assigned tasks."
            )

            return redirect("task_list")

    elif request.user.role not in ["ADMIN", "MANAGER"]:

        messages.error(
            request,
            "Permission denied."
        )

        return redirect("task_list")

    if request.method == "POST":

        form = TaskForm(
            request.POST,
            instance=task,
        )

        if form.is_valid():

            task = form.save()


            ActivityLog.objects.create(
                user=request.user,
                action="TASK_UPDATED",
                description=f'Updated task "{task.title}".'
            )

            if task.assignee:

                Notification.objects.create(

                    recipient=task.assignee,

                    title="Task Updated",

                    message=f'The task "{task.title}" has been updated.',

                    notification_type="TASK_UPDATED",

                )

            messages.success(

                request,

                "Task updated successfully."

            )

            return redirect(
                "task_detail",
                pk=task.pk,
            )

    else:

        form = TaskForm(
            instance=task,
        )

    return render(

        request,

        "tasks/task_form.html",

        {

            "form": form,

            "title": "Update Task",

        },

    )


@login_required
@role_required(["ADMIN", "MANAGER"])
def task_delete(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
    )

    ActivityLog.objects.create(
        user=request.user,
        action="TASK_DELETED",
        description=f'Deleted task "{task.title}".'
    )

    task.delete()

    messages.success(

        request,

        "Task deleted successfully."

    )

    return redirect("task_list")


@login_required
def kanban_board(request):

    if request.user.role == "EMPLOYEE":

        task_queryset = Task.objects.filter(
            assignee=request.user
        )

    else:

        task_queryset = Task.objects.all()

    context = {

        "todo_tasks": task_queryset.filter(
            status="TODO"
        ).select_related(
            "project",
            "assignee",
        ),

        "in_progress_tasks": task_queryset.filter(
            status="IN_PROGRESS"
        ).select_related(
            "project",
            "assignee",
        ),

        "review_tasks": task_queryset.filter(
            status="REVIEW"
        ).select_related(
            "project",
            "assignee",
        ),

        "done_tasks": task_queryset.filter(
            status="DONE"
        ).select_related(
            "project",
            "assignee",
        ),

        "blocked_tasks": task_queryset.filter(
            status="BLOCKED"
        ).select_related(
            "project",
            "assignee",
        ),

    }

    return render(
        request,
        "tasks/kanban_board.html",
        context,
    )