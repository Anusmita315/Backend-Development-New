from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from django.urls import reverse

from .models import Student

User = get_user_model()


class StudentAuthenticationTests(TestCase):
    def test_anonymous_user_is_redirected_from_student_list(self):
        response = self.client.get(reverse("student-list"))

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            "/accounts/login/?next=/api/students/",
        )

    def test_authenticated_user_can_access_student_list(self):
        Student.objects.create(name="Aarav", email="aarav@example.com")
        User.objects.create_user(username="studentuser", password="testpass123")
        self.assertTrue(
            self.client.login(username="studentuser", password="testpass123")
        )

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
                    }
                ]
            },
        )

    def test_authenticated_user_can_access_student_detail(self):
        student = Student.objects.create(name="Maya", email="maya@example.com")
        User.objects.create_user(username="reader", password="testpass123")
        self.client.login(username="reader", password="testpass123")

        response = self.client.get(
            reverse("student-detail", kwargs={"student_id": student.id})
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["student_id"], student.id)
        self.assertEqual(response.json()["name"], "Maya")

    def test_authenticated_secure_data_identifies_current_user(self):
        User.objects.create_user(username="reader", password="testpass123")
        self.client.login(username="reader", password="testpass123")

        response = self.client.get(reverse("secure-data"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"message": "You are authenticated.", "username": "reader"},
        )


class AuthorizationTests(TestCase):
    def test_staff_user_can_access_staff_endpoint(self):
        User.objects.create_user(
            username="staffuser",
            password="testpass123",
            is_staff=True,
        )
        self.client.login(username="staffuser", password="testpass123")

        response = self.client.get(reverse("staff-data"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Staff access granted."})

    def test_non_staff_user_is_redirected_from_staff_endpoint(self):
        User.objects.create_user(username="regularuser", password="testpass123")
        self.client.login(username="regularuser", password="testpass123")

        response = self.client.get(reverse("staff-data"))

        self.assertEqual(response.status_code, 302)
        self.assertIn("/admin/login/", response.url)

    def test_student_record_endpoint_requires_model_permission(self):
        user = User.objects.create_user(
            username="recordsuser",
            password="testpass123",
        )
        self.client.login(username="recordsuser", password="testpass123")

        denied_response = self.client.get(reverse("student-records"))
        self.assertEqual(denied_response.status_code, 403)

        permission = Permission.objects.get(
            content_type__app_label="students",
            codename="view_student",
        )
        user.user_permissions.add(permission)

        allowed_response = self.client.get(reverse("student-records"))
        self.assertEqual(allowed_response.status_code, 200)
        self.assertEqual(
            allowed_response.json(),
            {"message": "Student record access granted."},
        )


class LoginTests(TestCase):
    def test_login_page_is_available(self):
        response = self.client.get(reverse("login"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<h2>Login</h2>', html=True)

    def test_valid_credentials_establish_authenticated_session(self):
        User.objects.create_user(username="validuser", password="testpass123")

        response = self.client.post(
            reverse("login"),
            {"username": "validuser", "password": "testpass123"},
        )

        self.assertEqual(response.status_code, 302)
        self.assertIn("_auth_user_id", self.client.session)
        secure_response = self.client.get(reverse("secure-data"))
        self.assertEqual(secure_response.status_code, 200)
        self.assertEqual(secure_response.json()["username"], "validuser")

    def test_invalid_credentials_are_rejected(self):
        User.objects.create_user(username="validuser", password="testpass123")

        response = self.client.post(
            reverse("login"),
            {"username": "validuser", "password": "wrong-password"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("_auth_user_id", self.client.session)
        self.assertContains(response, "Please enter a correct username and password")
