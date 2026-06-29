from django.contrib import admin

from .models import Sprint


@admin.register(Sprint)
class SprintAdmin(admin.ModelAdmin):

    list_display = (
        "sprint_name",
        "status",
        "start_date",
        "end_date",
        "created_by",
        "created_at",
    )

    list_filter = (
        "status",
        "start_date",
        "end_date",
    )

    search_fields = (
        "sprint_name",
        "goal",
        "created_by__username",
        "created_by__full_name",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 20