from django.contrib.auth import get_user_model
from django.test import TestCase

from newspaper.models import Newspaper, Topic


class ModelTests(TestCase):
    def test_topic_str(self):
        topic = Topic.objects.create(name="Politics")
        self.assertEqual(str(topic), "Politics")

    def test_redactor_str(self):
        redactor = get_user_model().objects.create_user(
            username="john_doe",
            password="securepassword123",
            first_name="John",
            last_name="Doe",
            years_of_experience=5,
        )
        expected_str = (
            f"{redactor.username} ({redactor.first_name} {redactor.last_name})"
        )
        self.assertEqual(str(redactor), expected_str)

    def test_create_redactor_with_experience(self):
        redactor = get_user_model().objects.create_user(
            username="senior_editor",
            password="securepassword123",
            years_of_experience=10,
        )
        self.assertEqual(redactor.years_of_experience, 10)

    def test_newspaper_str(self):
        topic = Topic.objects.create(name="Crypto")
        newspaper = Newspaper.objects.create(
            title="Bitcoin Hits New High!",
            content="Full article content goes here...",
            topic=topic,
        )
        self.assertEqual(str(newspaper), newspaper.title)
