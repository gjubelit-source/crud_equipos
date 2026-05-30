from rest_framework import viewsets
from .models import Equipo
from .serializers import EquipoSerializer
from django.http import HttpResponse


class EquipoViewSet(viewsets.ModelViewSet):
    queryset = Equipo.objects.all()
    serializer_class = EquipoSerializer

def inicio(request):
    return HttpResponse("Hola, esta es la aplicación Equipos")