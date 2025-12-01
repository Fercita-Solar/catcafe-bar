from rest_framework import serializers
from .models import MenuItem

class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        # Asegúrate de que todos los nuevos campos estén aquí
        fields = [
            'id', 
            'name', 
            'price', 
            'description', 
            'is_available', 
            'category', 
            'is_vegan', 
            'allergen_info', 
            'cat_rating',
            'created', 
            'updated'
        ]