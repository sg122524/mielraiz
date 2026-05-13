from django.urls import path
from .views import detalle_producto
from . import views

urlpatterns = [
    path(
        'producto/<int:producto_id>/',
        detalle_producto,
        name='detalle_producto'
    ),
    
]