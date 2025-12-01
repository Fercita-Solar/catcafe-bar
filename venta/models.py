from django.db import models
from django.utils.timezone import now
from django.contrib.auth.models import User

#  MODELO CATEGORÍA (Relación 1 a N con Producto)
class Categoria(models.Model):
    nombre = models.CharField(max_length=50, verbose_name="Nombre de categoría")
    descripcion = models.TextField(blank=True, verbose_name="Descripción")
    creada = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    actualizada = models.DateTimeField(auto_now=True, verbose_name="Última actualización")

    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


# MODELO PRODUCTO (Relacionado con Categoría)
class Producto(models.Model):
    nombre = models.CharField(max_length=100, verbose_name="Nombre del producto")
    descripcion = models.TextField(verbose_name="Descripción del producto")
    precio = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Precio")
    disponible = models.BooleanField(default=True, verbose_name="Disponible")
    imagen = models.ImageField(upload_to="productos", null=True, blank=True, verbose_name="Imagen")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name="productos")
    creado = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    actualizado = models.DateTimeField(auto_now=True, verbose_name="Última actualización")

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['nombre']

    def __str__(self):
        return f"{self.nombre} (${self.precio})"


#  MODELO CLIENTE (Relacionado con los pedidos)
class Cliente(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, related_name="cliente")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono", blank=True)
    direccion = models.CharField(max_length=200, verbose_name="Dirección", blank=True)
    registrado = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de registro")

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['usuario__username']

    def __str__(self):
        return self.usuario.username


# MODELO PEDIDO (Relaciona Cliente con Productos)
class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="pedidos")
    productos = models.ManyToManyField(Producto, verbose_name="Productos")
    fecha_pedido = models.DateTimeField(default=now, verbose_name="Fecha del pedido")
    total = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Total")
    entregado = models.BooleanField(default=False, verbose_name="Entregado")

    class Meta:
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ['-fecha_pedido']

    def __str__(self):
        return f"Pedido #{self.id} de {self.cliente.usuario.username}"
