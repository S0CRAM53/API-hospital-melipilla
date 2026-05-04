# dashboard/views.py
from rest_framework import viewsets
from .models import Servicio, Cama, Indicador, ValorIndicador, GestionClinica, ListaEspera
from .serializers import (
    ServicioSerializer, CamaSerializer, IndicadorSerializer, 
    ValorIndicadorSerializer, GestionClinicaSerializer, ListaEsperaSerializer
)

class ServicioViewSet(viewsets.ModelViewSet):
    queryset = Servicio.objects.all()
    serializer_class = ServicioSerializer

class CamaViewSet(viewsets.ModelViewSet):
    queryset = Cama.objects.all()
    serializer_class = CamaSerializer
    filterset_fields = ['servicio', 'estado', 'nivel_cuidado'] 

class IndicadorViewSet(viewsets.ModelViewSet):
    queryset = Indicador.objects.all()
    serializer_class = IndicadorSerializer

class ValorIndicadorViewSet(viewsets.ModelViewSet):
    queryset = ValorIndicador.objects.all()
    serializer_class = ValorIndicadorSerializer
    filterset_fields = ['servicio', 'anio', 'mes', 'indicador']

class GestionClinicaViewSet(viewsets.ModelViewSet):
    queryset = GestionClinica.objects.all()
    serializer_class = GestionClinicaSerializer
    filterset_fields = ['servicio', 'anio', 'mes']

class ListaEsperaViewSet(viewsets.ModelViewSet):
    queryset = ListaEspera.objects.all()
    serializer_class = ListaEsperaSerializer
    filterset_fields = ['servicio', 'especialidad', 'tipo_atencion']