from django.contrib import admin
from .models import Noticia

class NoticiaAdmin(admin.ModelAdmin):
    list_display = ("titulo", "created", "updated")
    readonly_fields = ("created", "updated")

admin.site.register(Noticia, NoticiaAdmin)
