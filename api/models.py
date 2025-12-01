from django.db import models

class DietTag(models.Model):
    """Modelo para etiquetas dietéticas o de alérgenos (Vegano, Sin Gluten, Keto, etc.)."""
    name = models.CharField(max_length=50, unique=True, verbose_name="Etiqueta")
    slug = models.SlugField(unique=True, null=True, blank=True)

    class Meta:
        verbose_name = "Etiqueta Dietética"
        verbose_name_plural = "Etiquetas Dietéticas"

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    """Modelo para un elemento del menú del Cat Café."""
    
   
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    name = models.CharField(max_length=100, verbose_name='Nombre del Producto')
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Precio')
    description = models.TextField(verbose_name='Descripción Detallada')
    is_available = models.BooleanField(default=True, verbose_name='Disponible Hoy')
    category = models.CharField(max_length=50, default='Bebida', verbose_name='Categoría')
    is_vegan = models.BooleanField(default=False, verbose_name='Opción Vegana')
    allergen_info = models.CharField(max_length=200, blank=True, null=True, verbose_name='Información de Alérgenos')
    cat_rating = models.IntegerField(default=5, verbose_name='Puntuación (Máx 10)')
    
    tags = models.ManyToManyField(
        DietTag, 
        verbose_name="Filtros Dietéticos",
        blank=True # Permite que el campo esté vacío
    )

    class Meta:
        verbose_name = "Ítem de Menú API"
        verbose_name_plural = "Ítems de Menú API"
        
    def __str__(self):
        return self.name