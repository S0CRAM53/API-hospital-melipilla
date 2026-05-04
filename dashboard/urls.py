# dashboard/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    ServicioViewSet, CamaViewSet, IndicadorViewSet, 
    ValorIndicadorViewSet, GestionClinicaViewSet, ListaEsperaViewSet
)

# El router se encarga de crear todas las rutas CRUD automáticamente
router = DefaultRouter()
router.register(r'servicios', ServicioViewSet)
router.register(r'camas', CamaViewSet)
router.register(r'indicadores', IndicadorViewSet)
router.register(r'valores-indicadores', ValorIndicadorViewSet)
router.register(r'gestion-clinica', GestionClinicaViewSet)
router.register(r'lista-espera', ListaEsperaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]