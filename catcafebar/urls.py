from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


# Página de error 404 personalizada gatos
handler404 = 'gestion.views.custom_404'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),            # home, galería, etc.
    path('contact/', include('contact.urls')), # formulario
    path('noticias/', include('posteo.urls')), # publicaciones / noticias
    path('venta/', include('venta.urls')),     # ahora adaptado como MENÚ del café
    path('redes/', include('redes.urls')),     # redes sociales
    path('gestion/', include('gestion.urls')), # error 404 o dashboard
    path('accounts/', include('users.urls')), # Nuevas URLs de registro
    path('api/', include('api.urls')), # Incluimos la API
    path('data/', include('consumption.urls')), # Incluimos el consumidor
]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
