from unittest.mock import Mock, patch

import requests
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .models import Student
from .utils import get_external_data


class StudentAPITest(TestCase):
    def test_health_endpoint(self):
        response = self.client.get(reverse("health-check"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_student_list_endpoint(self):
        Student.objects.create(name="Aarav", email="aarav@example.com")
        Student.objects.create(name="Maya", email="maya@example.com")

        response = self.client.get(reverse("student-list"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "students": [
                    {
                        "student_id": 1,
                        "name": "Aarav",
                        "email": "aarav@example.com",
                    },
                    {
                        "student_id": 2,
                        "name": "Maya",
                        "email": "maya@example.com",
                    },
                ]
            },
        )

    def test_parameterized_student_detail_endpoint(self):
        Student.objects.create(
            id=42,
            name="Aarav",
            email="aarav42@example.com",
        )

        response = self.client.get(
            reverse("student-detail", kwargs={"student_id": 42})
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["student_id"], 42)

    def test_student_detail_returns_database_record(self):
        student = Student.objects.create(
            name="Maya",
            email="maya.db@example.com",
        )

        response = self.client.get(
            reverse("student-detail", kwargs={"student_id": student.id})
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {
                "student_id": student.id,
                "name": "Maya",
                "email": "maya.db@example.com",
            },
        )
        self.assertEqual(Student.objects.get(pk=student.id).email, student.email)


class ExternalServiceTests(SimpleTestCase):
    @patch("students.utils.requests.get")
    def test_external_service_success(self, mock_get):
        expected_data = {"userId": 1, "id": 1, "title": "A title", "body": "A body"}
        response = Mock()
        response.json.return_value = expected_data
        mock_get.return_value = response

        result = get_external_data(1)

        self.assertEqual(result["data"], expected_data)
        self.assertIsNone(result["error"])
        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=2,
        )
        response.raise_for_status.assert_called_once_with()

    @patch("students.utils.requests.get")
    def test_external_service_timeout(self, mock_get):
        mock_get.side_effect = requests.Timeout

        result = get_external_data(1)

        self.assertIsNone(result["data"])
        self.assertEqual(result["error"], "External service timed out")
