from django.contrib import admin

from .models import ActivityLog


@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):

    list_display = (

        "user",

        "action",

        "created_at",

    )

    list_filter = (

        "action",

        "created_at",

    )

    search_fields = (

        "user__username",

        "description",

    )

    ordering = (

        "-created_at",

    )

    readonly_fields = (

        "user",

        "action",

        "description",

        "created_at",

    )