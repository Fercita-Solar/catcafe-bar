from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import StaffRegistrationForm, CatLoverRegistrationForm

# Puedes usar CreateView para simplificar la lógica
class StaffRegisterView(CreateView):
    form_class = StaffRegistrationForm
    template_name = 'users/staff_register.html'
    success_url = reverse_lazy('home') # Redirigir a Home o a una página de éxito

    def form_valid(self, form):
        response = super().form_valid(form)
        # Opcional: Loguear al usuario automáticamente
        # login(self.request, self.object)
        return response

class CatLoverRegisterView(CreateView):
    form_class = CatLoverRegistrationForm
    template_name = 'users/catlover_register.html'
    success_url = reverse_lazy('home') # Redirigir a Home o a una página de éxito

    def form_valid(self, form):
        response = super().form_valid(form)
        # login(self.request, self.object)
        return response

# Create your views here.
