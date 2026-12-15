from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from rest_framework.authtoken.models import Token

from patients.models import Patient
from .models import MedicalRecord


class MedicalRecordAccessTests(APITestCase):
    def setUp(self):
        self.owner = User.objects.create_user("record-owner", password="Owner-Strong3!")
        self.other = User.objects.create_user("record-other", password="Other-Strong4!")
        self.owner_token = Token.objects.create(user=self.owner)
        self.other_token = Token.objects.create(user=self.other)
        self.owned_patient = Patient.objects.create(
            owner=self.owner,
            first_name="Owned",
            last_name="Patient",
            date_of_birth="1985-03-02",
            phone="555-0200",
            address="Owned address",
        )
        self.other_patient = Patient.objects.create(
            owner=self.other,
            first_name="Other",
            last_name="Patient",
            date_of_birth="1986-04-03",
            phone="555-0201",
            address="Other address",
        )
        self.record = MedicalRecord.objects.create(
            patient=self.owned_patient,
            diagnosis="Test diagnosis",
            treatment="Test treatment",
        )

    def test_record_list_requires_authentication(self):
        response = self.client.get("/api/records/records/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_record_list_is_owner_scoped(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.owner_token.key}")
        response = self.client.get("/api/records/records/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.other_token.key}")
        response = self.client.get("/api/records/records/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data, [])

    def test_user_cannot_create_record_for_another_users_patient(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.owner_token.key}")
        response = self.client.post(
            "/api/records/records/",
            {
                "patient": self.other_patient.id,
                "diagnosis": "Unauthorized",
                "treatment": "Unauthorized",
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

# Create your tests here.
