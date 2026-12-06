from django.test import SimpleTestCase
from django.urls import reverse


class NavigationTests(SimpleTestCase):
    def test_homepage_redirect(self):
        response = self.client.get("/")
        self.assertRedirects(
            response,
            reverse("reports:report_list"),
            fetch_redirect_response=False
        )