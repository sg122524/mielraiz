from django.shortcuts import render
from productos.models import Producto

def home(request):

    productos = Producto.objects.filter(disponible=True)

    return render(request, 'home.html', {
        'productos': productos
    })