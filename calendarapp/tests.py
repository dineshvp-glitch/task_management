from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class CalendarViewTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="tester",
            password="strong-password-123",
        )

    def test_calendar_view_handles_invalid_navigation_params(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse("calendar"),
            {"year": "NaN", "month": "NaN", "view": "month"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Task Calendar")
