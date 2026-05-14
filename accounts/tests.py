from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

User = get_user_model()


class AccountEndpointTests(APITestCase):
    """Tests for authentication and user endpoints."""

    def setUp(self):
        """Prepare user."""
        self.user = User.objects.create_user(
            email="test@gmail.com",
            phone="87000000000",
            password="Test12345!",
        )

    def test_register_success(self):
        response = self.client.post("/api/auth/register/", {
            "email": "new@gmail.com",
            "phone": "87001111111",
            "first_name": "New",
            "last_name": "User",
            "password": "Test12345!",
        })
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_register_without_password_bad(self):
        response = self.client.post("/api/auth/register/", {
            "email": "bad@gmail.com",
            "phone": "87002222222",
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_register_duplicate_email_bad(self):
        response = self.client.post("/api/auth/register/", {
            "email": "test@gmail.com",
            "phone": "87003333333",
            "password": "Test12345!",
        })
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_login_success(self):
        response = self.client.post("/api/auth/login/", {
            "email": "test@gmail.com",
            "password": "Test12345!",
        })
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_login_wrong_password_bad(self):
        response = self.client.post("/api/auth/login/", {
            "email": "test@gmail.com",
            "password": "wrongpass",
        })
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_login_empty_data_bad(self):
        response = self.client.post("/api/auth/login/", {})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_me_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.get("/api/users/me/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_me_unauthorized_bad(self):
        response = self.client.get("/api/users/me/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patch_me_success(self):
        self.client.force_authenticate(user=self.user)
        response = self.client.patch("/api/users/me/", {"first_name": "Updated"})
        self.assertEqual(response.status_code, status.HTTP_200_OK)