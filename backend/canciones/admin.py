from django.contrib import admin
from .models import Alabanza, ItemCarpeta


@admin.register(Alabanza)
class AlabanzaAdmin(admin.ModelAdmin):
    # Columnas que verá tu equipo en la lista principal
    list_display = ('titulo', 'numero_himno', 'categoria', 'tonalidad')
    
    # Menú lateral derecho para filtrar con un clic
    list_filter = ('categoria', 'tonalidad')
    
    # Barra de búsqueda superior (busca por título o número de himno)
    search_fields = ('titulo', 'numero_himno')
    
    # Orden por defecto (alfabético por título)
    ordering = ('titulo',)

# Register your models here.

@admin.register(ItemCarpeta)
class ItemCarpetaAdmin(admin.ModelAdmin):
    #Columnas que verá tu equipo en la lista principal
    list_display = ('titulo', 'categoria', 'tono_hombre', 'tono_mujer', 'es_nuevo')

    list_filter = ('categoria', 'tono_hombre','es_nuevo')

    search_fields = ('titulo', 'tono_hombre')

    ordering = ('titulo',)






