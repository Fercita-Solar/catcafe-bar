from django.shortcuts import render
from .models import Producto, Categoria

def menu(request):
    categoria_id = request.GET.get('categoria')
    disponibles = request.GET.get('disponibles')

    productos = Producto.objects.all()

    if categoria_id:
        productos = productos.filter(categoria_id=categoria_id)
    if disponibles:
        productos = productos.filter(disponible=True)

    categorias = Categoria.objects.all()

    return render(request, 'venta/menu.html', {
        'productos': productos,
        'categorias': categorias,
        'categoria_id': categoria_id,
    })
