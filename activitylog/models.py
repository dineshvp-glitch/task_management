from django.conf import settings
from django.db import models


class ActivityLog(models.Model):

    ACTION_CHOICES = [

        ("PROJECT_CREATED", "Project Created"),

        ("PROJECT_UPDATED", "Project Updated"),

        ("PROJECT_DELETED", "Project Deleted"),

        ("TASK_CREATED", "Task Created"),

        ("TASK_UPDATED", "Task Updated"),

        ("TASK_DELETED", "Task Deleted"),

        ("COMMENT_ADDED", "Comment Added"),

        ("FILE_UPLOADED", "File Uploaded"),

        ("LOGIN", "User Login"),

        ("LOGOUT", "User Logout"),

    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="activity_logs",
    )

    action = models.CharField(
        max_length=50,
        choices=ACTION_CHOICES,
    )

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return f"{self.user} - {self.action}"