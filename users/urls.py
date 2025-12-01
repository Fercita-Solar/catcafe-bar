from django.urls import path
from . import views

urlpatterns = [
    path('staff/register/', views.StaffRegisterView.as_view(), name='staff_register'),
    path('catlover/register/', views.CatLoverRegisterView.as_view(), name='catlover_register'),
]