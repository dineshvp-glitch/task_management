from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SprintForm
from .models import Sprint


@login_required
def sprint_list(request):

    sprints = Sprint.objects.select_related(
        "created_by"
    ).all().order_by("-created_at")

    return render(
        request,
        "sprints/sprint_list.html",
        {
            "sprints": sprints,
        },
    )


@login_required
def create_sprint(request):

    if request.method == "POST":

        form = SprintForm(request.POST)

        if form.is_valid():

            sprint = form.save(commit=False)

            sprint.created_by = request.user

            sprint.save()

            messages.success(
                request,
                "Sprint created successfully.",
            )

            return redirect("sprint_list")

    else:

        form = SprintForm()

    return render(
        request,
        "sprints/sprint_form.html",
        {
            "form": form,
            "title": "Create Sprint",
        },
    )


@login_required
def sprint_detail(request, pk):

    sprint = get_object_or_404(
        Sprint,
        pk=pk,
    )

    return render(
        request,
        "sprints/sprint_detail.html",
        {
            "sprint": sprint,
        },
    )


@login_required
def sprint_update(request, pk):

    sprint = get_object_or_404(
        Sprint,
        pk=pk,
    )

    if request.method == "POST":

        form = SprintForm(
            request.POST,
            instance=sprint,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Sprint updated successfully.",
            )

            return redirect(
                "sprint_detail",
                pk=sprint.pk,
            )

    else:

        form = SprintForm(
            instance=sprint,
        )

    return render(
        request,
        "sprints/sprint_form.html",
        {
            "form": form,
            "title": "Update Sprint",
        },
    )


@login_required
def sprint_delete(request, pk):

    sprint = get_object_or_404(
        Sprint,
        pk=pk,
    )

    sprint.delete()

    messages.success(
        request,
        "Sprint deleted successfully.",
    )

    return redirect("sprint_list")