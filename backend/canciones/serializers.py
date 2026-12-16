from rest_framework import serializers
from .models import Alabanza, ItemCarpeta

class AlabanzaSerializer(serializers.ModelSerializer):
    # Campos extra opcionales para que React reciba el texto bonito (ej: "C - Do" o "Alabanza Especial")
    categoria_nombre = serializers.CharField(source='get_categoria_display', read_only=True)
    tonalidad_nombre = serializers.CharField(source='get_tonalidad_display', read_only=True)

    class Meta:
        model = Alabanza
        fields = [
            'id',
            'titulo',
            'categoria',
            'categoria_nombre',
            'numero_himno',
            'tonalidad',
            'tonalidad_nombre',
            'letra_acordes',
            'link',
            'creado_en',
        ]

class ItemCarpetaSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='get_categoria_display', read_only=True)
    es_nuevo = serializers.BooleanField(source='es_nuevo_vigente', read_only=True)

    class Meta:
        model = ItemCarpeta
        fields = [
            'id',
            'titulo',
            'categoria',
            'categoria_nombre',
            'tono_hombre',
            'tono_mujer',
            'letra_acordes',
            'es_nuevo',
        ]