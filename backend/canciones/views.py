from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Alabanza, ItemCarpeta
from .serializers import AlabanzaSerializer, ItemCarpetaSerializer


class AlabanzaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    Vista de solo lectura (GET): permite listar todas las alabanzas
    o ver el detalle de una sola. Los músicos no pueden borrar ni editar desde aquí.
    """
    queryset = Alabanza.objects.all().order_by('titulo')
    serializer_class = AlabanzaSerializer

    # Activamos los motores de filtro y búsqueda
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    
    # Filtros exactos por URL (ej: ?categoria=corito&tonalidad=G)
    filterset_fields = ['categoria', 'tonalidad']
    
    # Buscador de texto libre (ej: ?search=grande o ?search=45)
    search_fields = ['titulo', 'numero_himno']

class ItemCarpetaViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ItemCarpeta.objects.all().order_by('titulo')
    serializer_class = ItemCarpetaSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['categoria', 'tono_hombre']
    search_fields = ['titulo']