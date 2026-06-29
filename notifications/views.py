from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Notification


@login_required
def notification_list(request):

    notifications = Notification.objects.filter(
        recipient=request.user
    ).order_by("-created_at")

    context = {

        "notifications": notifications,

    }

    return render(
        request,
        "notifications/notification_list.html",
        context,
    )


@login_required
def mark_notification_read(request, pk):

    notification = get_object_or_404(
        Notification,
        pk=pk,
        recipient=request.user,
    )

    notification.is_read = True

    notification.save()

    messages.success(
        request,
        "Notification marked as read."
    )

    return redirect("notification_list")


@login_required
def mark_all_notifications_read(request):

    Notification.objects.filter(
        recipient=request.user,
        is_read=False,
    ).update(
        is_read=True,
    )

    messages.success(
        request,
        "All notifications marked as read."
    )

    return redirect("notification_list")


@login_required
def delete_notification(request, pk):

    notification = get_object_or_404(
        Notification,
        pk=pk,
        recipient=request.user,
    )

    notification.delete()

    messages.success(
        request,
        "Notification deleted successfully."
    )

    return redirect("notification_list")