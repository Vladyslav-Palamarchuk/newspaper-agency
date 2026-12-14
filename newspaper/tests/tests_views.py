from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from newspaper.models import Newspaper, Topic

TOPIC_LIST_URL = reverse("newspaper:topic-list")
NEWSPAPER_LIST_URL = reverse("newspaper:newspaper-list")
REDACTOR_LIST_URL = reverse("newspaper:redactor-list")


class SecurityTests(TestCase):
    def test_unauthenticated_user_redirected_to_login(self):
        response = self.client.get(NEWSPAPER_LIST_URL)
        self.assertEqual(response.status_code, 302)


class SearchTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="logged_in_editor",
            password="password123",
            years_of_experience=3,
        )
        self.client.force_login(self.user)

    def test_search_topic_by_name(self):
        topic1 = Topic.objects.create(name="Politics")
        topic2 = Topic.objects.create(name="Economy")
        response = self.client.get(TOPIC_LIST_URL, {"name": "Poli"})
        self.assertIn(topic1, response.context["topic_list"])
        self.assertNotIn(topic2, response.context["topic_list"])

    def test_search_newspaper_by_title(self):
        topic = Topic.objects.create(name="Tech")
        newspaper1 = Newspaper.objects.create(
            title="Artificial Intelligence in 2026",
            content="AI news...",
            topic=topic,
        )
        newspaper2 = Newspaper.objects.create(
            title="Weather Forecast for Tomorrow",
            content="Sunny weather...",
            topic=topic,
        )
        response = self.client.get(
            NEWSPAPER_LIST_URL, {"title": "Intelligence"}
        )
        self.assertIn(newspaper1, response.context["newspaper_list"])
        self.assertNotIn(newspaper2, response.context["newspaper_list"])

    def test_search_redactor_by_username(self):
        redactor2 = get_user_model().objects.create_user(
            username="taras_shevchenko",
            password="password123",
            years_of_experience=15,
        )
        response = self.client.get(REDACTOR_LIST_URL, {"username": "taras"})
        self.assertIn(redactor2, response.context["redactor_list"])
        self.assertNotIn(self.user, response.context["redactor_list"])


class ToggleAssignTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="test_author",
            password="password123",
        )
        self.client.force_login(self.user)

        self.topic = Topic.objects.create(name="Science")
        self.newspaper = Newspaper.objects.create(
            title="Space Mission",
            content="Mars rover...",
            topic=self.topic,
        )

    def test_toggle_assign_user_to_newspaper(self):
        toggle_url = reverse(
            "newspaper:toggle-newspaper-assign",
            kwargs={"pk": self.newspaper.id},
        )
        self.assertNotIn(self.user, self.newspaper.publishers.all())
        self.client.get(toggle_url)
        self.assertIn(self.user, self.newspaper.publishers.all())
        self.client.get(toggle_url)
        self.assertNotIn(self.user, self.newspaper.publishers.all())
