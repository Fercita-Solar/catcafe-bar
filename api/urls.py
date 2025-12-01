from django.urls import path
from . import views

urlpatterns = [
    path('menu/', views.MenuListCreateAPIView.as_view(), name='menu-list-create-api'),
]