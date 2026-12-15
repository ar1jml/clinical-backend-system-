from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token

from .models import Patient


class PatientAccessTests(APITestCase):
    def setUp(self):
        self.owner = User.objects.create_user("owner", password="Owner-Strong1!")
        self.other = User.objects.create_user("other", password="Other-Strong2!")
        self.owner_token = Token.objects.create(user=self.owner)
        self.other_token = Token.objects.create(user=self.other)
        self.patient = Patient.objects.create(
            owner=self.owner,
            first_name="Test",
            last_name="Patient",
            date_of_birth="1980-01-01",
            phone="555-0100",
            address="Test address",
        )

    def test_patient_list_requires_authentication(self):
        response = self.client.get("/api/patients/patients/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_patient_list_is_owner_scoped(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.owner_token.key}")
        response = self.client.get("/api/patients/patients/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.other_token.key}")
        response = self.client.get("/api/patients/patients/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])

    def test_create_assigns_authenticated_owner(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.owner_token.key}")
        response = self.client.post(
            "/api/patients/patients/",
            {
                "first_name": "New",
                "last_name": "Patient",
                "date_of_birth": "1990-05-10",
                "phone": "555-0101",
                "address": "New address",
                "owner": self.other.id,
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        created = Patient.objects.get(id=response.data["id"])
        self.assertEqual(created.owner, self.owner)

# Create your tests here.
