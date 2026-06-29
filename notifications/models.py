from django.conf import settings
from django.db import models


class Notification(models.Model):

    NOTIFICATION_TYPES = [

        ("TASK_ASSIGNED", "Task Assigned"),

        ("TASK_UPDATED", "Task Updated"),

        ("COMMENT_ADDED", "Comment Added"),

        ("DEADLINE", "Deadline Reminder"),

        ("OVERDUE", "Overdue Task"),

        ("GENERAL", "General"),

    ]

    recipient = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notifications",
    )

    title = models.CharField(
        max_length=255,
    )

    message = models.TextField()

    notification_type = models.CharField(
        max_length=30,
        choices=NOTIFICATION_TYPES,
        default="GENERAL",
    )

    is_read = models.BooleanField(
        default=False,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return f"{self.recipient} - {self.title}"