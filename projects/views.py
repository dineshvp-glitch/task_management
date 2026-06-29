from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.decorators import role_required

from .forms import ProjectForm
from .models import Project


@login_required
def project_list(request):

    projects = Project.objects.all().order_by("-created_at")

    search = request.GET.get("search", "")
    status = request.GET.get("status", "")

    if search:

        projects = projects.filter(
            Q(project_name__icontains=search) |
            Q(description__icontains=search)
        )

    if status:

        projects = projects.filter(status=status)

    paginator = Paginator(projects, 6)

    page_number = request.GET.get("page")

    page_obj = paginator.get_page(page_number)

    context = {

        "projects": page_obj,

        "page_obj": page_obj,

        "search": search,

        "status": status,

    }

    return render(
        request,
        "projects/project_list.html",
        context,
    )


@login_required
@role_required(["ADMIN", "MANAGER"])
def create_project(request):

    if request.method == "POST":

        form = ProjectForm(request.POST)

        if form.is_valid():

            project = form.save(commit=False)

            project.created_by = request.user

            project.save()

            form.save_m2m()

            messages.success(
                request,
                "Project created successfully."
            )

            return redirect("project_list")

    else:

        form = ProjectForm()

    return render(
        request,
        "projects/project_form.html",
        {
            "form": form,
            "title": "Create Project",
        },
    )


@login_required
def project_detail(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
    )

    return render(
        request,
        "projects/project_detail.html",
        {
            "project": project,
        },
    )


@login_required
@role_required(["ADMIN", "MANAGER"])
def project_update(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
    )

    if request.method == "POST":

        form = ProjectForm(
            request.POST,
            instance=project,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Project updated successfully."
            )

            return redirect("project_list")

    else:

        form = ProjectForm(
            instance=project,
        )

    return render(
        request,
        "projects/project_form.html",
        {
            "form": form,
            "title": "Update Project",
        },
    )


@login_required
@role_required(["ADMIN"])
def project_delete(request, pk):

    project = get_object_or_404(
        Project,
        pk=pk,
    )

    project.delete()

    messages.success(
        request,
        "Project deleted successfully."
    )

    return redirect("project_list")