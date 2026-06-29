from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import ActivityLog


@login_required
def activity_log_list(request):

    if request.user.role == "ADMIN":

        logs = ActivityLog.objects.select_related(
            "user"
        ).all()

    else:

        logs = ActivityLog.objects.select_related(
            "user"
        ).filter(
            user=request.user
        )

    context = {

        "logs": logs,

    }

    return render(
        request,
        "activitylog/activity_log_list.html",
        context,
    )