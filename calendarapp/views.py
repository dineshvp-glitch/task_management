import calendar
from datetime import date, timedelta

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from tasks.models import Task


def _get_valid_year_month(request, today):
    def parse_value(value, default):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default

    year = parse_value(request.GET.get("year"), today.year)
    month = parse_value(request.GET.get("month"), today.month)

    if month > 12:
        month = 1
        year += 1
    elif month < 1:
        month = 12
        year -= 1

    return year, month


@login_required
def calendar_view(request):

    today = date.today()

    # Get year and month from query parameters or use current
    year, month = _get_valid_year_month(request, today)

    month_calendar = calendar.monthcalendar(year, month)

    tasks = Task.objects.filter(
        start_date__year=year,
        start_date__month=month,
    ).select_related(
        "project",
        "assignee",
    )

    # Calculate previous and next month for navigation
    first_day = date(year, month, 1)
    prev_month_date = first_day - timedelta(days=1)
    next_month_date = first_day + timedelta(days=32)

    context = {
        "today": today,
        "year": year,
        "month": calendar.month_name[month],
        "month_num": month,
        "month_calendar": month_calendar,
        "tasks": tasks,
        "prev_year": prev_month_date.year,
        "prev_month": prev_month_date.month,
        "next_year": next_month_date.year,
        "next_month": next_month_date.month,
    }

    return render(
        request,
        "calendarapp/calendar.html",
        context,
    )