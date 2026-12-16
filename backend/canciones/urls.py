from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AlabanzaViewSet
from .views import ItemCarpetaViewSet

router = DefaultRouter()
router.register(r'alabanzas', AlabanzaViewSet, basename='alabanza')
router.register(r'carpeta', ItemCarpetaViewSet, basename='carpeta')

urlpatterns = [
    path('', include(router.urls)),
]