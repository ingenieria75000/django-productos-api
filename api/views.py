from django.shortcuts import render, redirect
from .models import Producto, Pedido

def index(request):
    productos = Producto.objects.all()
    return render(request, 'api/index.html', {'productos': productos})

def comprar(request, producto_id):
    producto = Producto.objects.get(id=producto_id)
    pedido = Pedido.objects.create(producto=producto, cantidad=1, pagado=True)
    return redirect('index')
