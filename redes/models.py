from django.db import models
from django.utils import timezone

class RedesSociales(models.Model):
    key = models.SlugField(verbose_name="Nombre Clave", max_length=100, default='default_key', unique=True)
    name = models.CharField(max_length=50, verbose_name="N.Red",default='default_name')
    url = models.URLField(verbose_name="RR.SS.", max_length=200, null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Fecha de edición")

    class Meta:
        verbose_name = "Red Social"
        verbose_name_plural = "Redes Sociales"

    def __str__(self):
        return self.name
    
    