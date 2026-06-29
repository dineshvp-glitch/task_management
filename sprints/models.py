from django.conf import settings
from django.db import models


class Sprint(models.Model):

    STATUS_CHOICES = [

        ("PLANNING", "Planning"),

        ("ACTIVE", "Active"),

        ("COMPLETED", "Completed"),

    ]

    sprint_name = models.CharField(
        max_length=200,
    )

    goal = models.TextField(
        blank=True,
    )

    start_date = models.DateField()

    end_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PLANNING",
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_sprints",
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:

        ordering = ["-created_at"]

    def __str__(self):

        return self.sprint_name