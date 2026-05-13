from django.urls import path
from .views import mapa_fincas

urlpatterns = [
    path('mapa/', mapa_fincas, name='mapa'),
]