from rest_framework import generics
from .models import MenuItem
from .serializers import MenuItemSerializer

# Implementa GET (lista) y POST (creación)
class MenuListCreateAPIView(generics.ListCreateAPIView):
    # GET: Devuelve la lista de hechos de gatos
    # POST: Permite crear un nuevo hecho de gato
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    # Por defecto, DRF no requiere autenticación si no se especifica

# Create your views here.
