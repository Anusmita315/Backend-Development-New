from unittest.mock import Mock, patch

import requests
from django.test import TestCase

from .utils import get_external_data


class ExternalDataServiceTests(TestCase):
    @patch("students.utils.requests.get")
    def test_get_external_data_returns_mocked_response(self, mock_get):
        expected_data = {"userId": 1, "id": 1, "title": "A title", "body": "A body"}
        response = Mock()
        response.json.return_value = expected_data
        mock_get.return_value = response

        result = get_external_data(1)

        self.assertEqual(result, {"data": expected_data, "error": None})
        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=2,
        )
        response.raise_for_status.assert_called_once_with()

    @patch("students.utils.requests.get")
    def test_get_external_data_handles_timeout(self, mock_get):
        mock_get.side_effect = requests.Timeout

        result = get_external_data(1)

        self.assertEqual(
            result,
            {"data": None, "error": "External service timed out"},
        )


class ExternalDataViewTests(TestCase):
    @patch("students.views.get_external_data")
    def test_external_service_error_returns_503(self, mock_get_external_data):
        mock_get_external_data.return_value = {
            "data": None,
            "error": "External service timed out",
        }

        response = self.client.get("/api/students/external/1/")

        self.assertEqual(response.status_code, 503)
        self.assertJSONEqual(
            response.content,
            {"error": "External service timed out"},
        )
