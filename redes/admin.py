from django.contrib import admin
from .models import RedesSociales

@admin.register(RedesSociales)
class RedesSociales(admin.ModelAdmin):
    list_display = ('name', 'key', 'url', 'created', 'updated')
    search_fields = ('name', 'key')
    readonly_fields = ('created', 'updated')
    list_filter = ('created',)
    ordering = ('-created',)
