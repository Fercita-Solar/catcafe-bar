from django.urls import path
from . import views

app_name = 'redes'

urlpatterns = [
    path('', views.redes_list, name='redes_list'),
]