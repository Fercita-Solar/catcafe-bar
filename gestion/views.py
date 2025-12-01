from django.shortcuts import render

# Función que maneja el error 404 (página no encontrada)
# Django la busca automáticamente si está configurada en urls.py
def custom_404(request, exception):
    # 'gestion/404.html' es el nombre de la plantilla que acabas de guardar
    return render(request, 'gestion/404.html', status=404)