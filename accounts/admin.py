from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'full_name',
        'email',
        'role',
        'is_staff',
    )

    fieldsets = UserAdmin.fieldsets + (
        (
            "Additional Information",
            {
                "fields": (
                    "full_name",
                    "designation",
                    "department",
                    "phone",
                    "profile_picture",
                    "role",
                )
            },
        ),
    )