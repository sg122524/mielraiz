from django.shortcuts import redirect, render
from productos.models import Producto
from .carrito import Carrito
from django.contrib.auth.decorators import login_required

@login_required
def agregar_producto(request, producto_id):

    carrito = Carrito(request)

    producto = Producto.objects.get(id=producto_id)

    carrito.agregar(producto)

    return redirect(request.META.get('HTTP_REFERER'))

@login_required
def eliminar_producto(request, producto_id):

    carrito = Carrito(request)

    producto = Producto.objects.get(id=producto_id)

    carrito.eliminar(producto)

    return redirect(request.META.get('HTTP_REFERER'))

@login_required
def restar_producto(request, producto_id):

    carrito = Carrito(request)

    producto = Producto.objects.get(id=producto_id)

    carrito.restar(producto)

    return redirect(request.META.get('HTTP_REFERER'))

@login_required
def limpiar_carrito(request):

    carrito = Carrito(request)

    carrito.limpiar()

    return redirect('carrito')

@login_required
def ver_carrito(request):

    return render(request, 'carrito.html')