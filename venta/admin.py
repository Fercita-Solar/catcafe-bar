from django.contrib import admin
from .models import Categoria, Producto, Cliente, Pedido

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'creada', 'actualizada')
    search_fields = ('nombre',)
    ordering = ('nombre',)
    list_filter = ('creada',)
    date_hierarchy = 'creada'


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible', 'categoria', 'actualizado')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('disponible', 'categoria')
    ordering = ('nombre',)
    list_editable = ('precio', 'disponible')


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'telefono', 'direccion', 'registrado')
    search_fields = ('usuario__username',)
    date_hierarchy = 'registrado'


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'cliente', 'fecha_pedido', 'total', 'entregado')
    list_filter = ('entregado', 'fecha_pedido')
    search_fields = ('cliente__usuario__username',)
    ordering = ('-fecha_pedido',)
    date_hierarchy = 'fecha_pedido'
