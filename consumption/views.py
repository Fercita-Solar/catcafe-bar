# consumption/views.py
import requests
from django.shortcuts import render

# NOTA: La URL ya está configurada para el endpoint de Menú
API_URL = 'http://127.0.0.1:8000/api/menu/'

def menu_from_api(request):
    """
    Consume el método GET de la API local de MenuItem y renderiza los datos.
    Esta función es el requisito de "consumo de API" (E4).
    """
    # Inicializamos las variables que se enviarán al template
    menu_items = []
    error_message = None
    
    try:
        # Petición GET a la API local
        response = requests.get(API_URL)
        response.raise_for_status() # Lanza HTTPError si hay un error
        
        # Guardamos la respuesta JSON en la variable 'menu_items'
        menu_items = response.json() 
        
    except requests.exceptions.RequestException as e:
        # Manejo de error si la API no está corriendo o hay un problema de conexión
        error_message = f"Error al consumir la API: {e}. ¿El servidor está activo?"

    context = {
        'menu_items': menu_items,    # Contiene la lista de ítems del menú
        'error_message': error_message # Contiene el error si falló la conexión
    }
    
    # Renderizamos la plantilla final corregida
    return render(request, 'consumption/menu_api.html', context)
