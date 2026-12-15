from rest_framework import serializers
from .models import MedicalRecord

class MedicalRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalRecord
        fields = "__all__"

    def validate_patient(self, patient):
        request = self.context["request"]
        if patient.owner_id != request.user.id:
            raise serializers.ValidationError("The selected patient is not accessible.")
        return patient