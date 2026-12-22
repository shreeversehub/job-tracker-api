from rest_framework import status
from rest_framework.test import APITestCase

from .models import Application


class ApplicationAPITests(APITestCase):
    def setUp(self):
        self.app = Application.objects.create(company="Acme", role="Intern", applied_on="2026-01-10")
        self.list_url = "/api/applications/"
        self.detail_url = f"/api/applications/{self.app.id}/"

    def test_create(self):
        data = {"company": "Globex", "role": "Backend Intern", "applied_on": "2026-02-01"}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["status"], "applied")

    def test_list_and_retrieve(self):
        self.assertEqual(self.client.get(self.list_url).data["count"], 1)
        self.assertEqual(self.client.get(self.detail_url).data["company"], "Acme")

    def test_update(self):
        response = self.client.patch(self.detail_url, {"status": "interview"})
        self.assertEqual(response.data["status"], "interview")

    def test_delete(self):
        response = self.client.delete(self.detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Application.objects.exists())

    def test_future_date_rejected(self):
        data = {"company": "X", "role": "Y", "applied_on": "2999-01-01"}
        response = self.client.post(self.list_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_filter_and_search(self):
        self.assertEqual(self.client.get(self.list_url + "?status=offer").data["count"], 0)
        self.assertEqual(self.client.get(self.list_url + "?search=acm").data["count"], 1)
