from django.test import TestCase, Client
from django.urls import reverse

class LandingPageTests(TestCase):
    def setUp(self):
        """Set up test client"""
        self.client = Client()

    def test_landing_page_loads(self):
        """Test that landing page loads successfully"""
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'landing/index.html')
        self.assertContains(response, 'Start For Free')
