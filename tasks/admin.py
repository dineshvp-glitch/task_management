from django.contrib import admin

from .models import Task, Comment, Attachment


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "project",
        "priority",
        "status",
        "assignee",
        "due_date",
    )

    list_filter = (
        "status",
        "priority",
    )

    search_fields = (
        "title",
        "description",
    )


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):

    list_display = (
        "task",
        "user",
        "created_at",
    )

    search_fields = (
        "comment",
    )


@admin.register(Attachment)
class AttachmentAdmin(admin.ModelAdmin):

    list_display = (
        "task",
        "uploaded_by",
        "uploaded_at",
    )

    search_fields = (
        "task__title",
    )