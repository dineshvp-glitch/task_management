from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [

    path("admin/", admin.site.urls),

    path("", include("dashboard.urls")),

    path("accounts/", include("accounts.urls")),

    path("projects/", include("projects.urls")),

    path("tasks/", include("tasks.urls")),

    path("notifications/", include("notifications.urls")),

    path("calendar/", include("calendarapp.urls")),

    path("reports/", include("reports.urls")),

    path("sprints/", include("sprints.urls")),

    path("api/", include("api.urls")),

    path("activity/", include("activitylog.urls")),

]

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )