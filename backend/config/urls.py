from django.contrib import admin
from django.urls import path, include  # <-- Agrega 'include' aquí

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('canciones.urls')),  # <-- Agrega esta línea
]