from django.test import TestCase
from django.urls import reverse

class SimpleViewTest(TestCase):
    def test_get_view_returns_hello(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content, b"hello")