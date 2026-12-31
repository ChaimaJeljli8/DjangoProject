from rest_framework import viewsets
from .serializers import SpecialtySerializer
from .models import Specialty

class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer
    