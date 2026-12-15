from django.test import TestCase
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from rest_framework.test import APITestCase
from rest_framework import status

from .serializers import RegisterSerializer


class AccountTests(APITestCase):
    def test_registration_rejects_common_password(self):
        serializer = RegisterSerializer(
            data={
                "username": "new-user",
                "email": "new@example.com",
                "password": "password",
            }
        )
        self.assertFalse(serializer.is_valid())
        self.assertIn("password", serializer.errors)

    def test_registration_accepts_strong_password(self):
        serializer = RegisterSerializer(
            data={
                "username": "new-user",
                "email": "new@example.com",
                "password": "X7!vP4$kQ9@z",
            }
        )
        self.assertTrue(serializer.is_valid(), serializer.errors)
