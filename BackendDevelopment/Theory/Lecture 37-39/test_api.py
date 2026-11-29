import json
import unittest
from urllib.request import urlopen


FASTAPI_URL = "http://127.0.0.1:8000"
EXPRESS_URL = "http://127.0.0.1:3000"
EXPECTED_STUDENTS = [
    {"id": 1, "name": "Aarav", "course": "Backend Development"},
    {"id": 2, "name": "Diya", "course": "Backend Development"},
]


def get_json(base_url, path):
    with urlopen(base_url + path, timeout=5) as response:
        if response.status != 200:
            raise AssertionError(f"Expected HTTP 200 for {path}, got {response.status}")
        return json.load(response)


class StudentApiSmokeTests(unittest.TestCase):
    def test_fastapi_root(self):
        self.assertEqual(
            get_json(FASTAPI_URL, "/"),
            {
                "application": "Student API",
                "framework": "FastAPI",
                "status": "running",
            },
        )

    def test_express_root(self):
        self.assertEqual(
            get_json(EXPRESS_URL, "/"),
            {
                "application": "Student API",
                "framework": "Express",
                "status": "running",
            },
        )

    def test_fastapi_health(self):
        self.assertEqual(get_json(FASTAPI_URL, "/health"), {"status": "healthy"})

    def test_express_health(self):
        self.assertEqual(get_json(EXPRESS_URL, "/health"), {"status": "healthy"})

    def test_fastapi_students(self):
        self.assertEqual(get_json(FASTAPI_URL, "/students"), EXPECTED_STUDENTS)

    def test_express_students(self):
        self.assertEqual(get_json(EXPRESS_URL, "/students"), EXPECTED_STUDENTS)

    def test_student_list_contract_matches(self):
        self.assertEqual(
            get_json(FASTAPI_URL, "/students"),
            get_json(EXPRESS_URL, "/students"),
        )

    def test_fastapi_docs_are_available(self):
        with urlopen(FASTAPI_URL + "/docs", timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertIn(b"Swagger UI", response.read())


if __name__ == "__main__":
    unittest.main(verbosity=2)
