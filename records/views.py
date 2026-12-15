
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import MedicalRecord
from .serializers import MedicalRecordSerializer

class MedicalRecordViewSet(ModelViewSet):
    queryset = MedicalRecord.objects.none()
    serializer_class = MedicalRecordSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = "id"
    lookup_value_regex = "[0-9]+"

    def get_queryset(self):
        return MedicalRecord.objects.filter(patient__owner=self.request.user)