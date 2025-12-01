from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.menu_from_api, name='menu_from_api'),
]