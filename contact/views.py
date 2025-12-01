from django.shortcuts import render, redirect
from django.urls import reverse
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages # <---IMPORTAR MENSAJES
from .forms import ContactForm
import logging


logger = logging.getLogger(__name__)

def contact(request):
    """
    Vista que maneja el formulario de contacto y el envío de correo 
    al Sandbox de Mailtrap al ser válido el POST.
    """
    # Instancia del formulario: si hay POST se carga la data, si no queda vacío
    contact_form = ContactForm(request.POST or None)

    if request.method == "POST" and contact_form.is_valid():
        # Obtener datos limpios
        name = contact_form.cleaned_data.get('name')
        email = contact_form.cleaned_data.get('email')
        content = contact_form.cleaned_data.get('content')

        # Preparar el mensaje para Mailtrap
        subject = f"Mensaje de Contacto (Cat Café) de: {name}"
        full_message = (
            f"Mensaje de: {name}\n"
            f"Email de contacto: {email}\n\n"
            f"Contenido:\n{content}"
        )

        try:
            send_mail(
                subject,
                full_message,
                settings.DEFAULT_FROM_EMAIL,
                ['admin@catcafebar.cl'],
                fail_silently=False,
            )
            messages.success(request, '¡Gracias por contactarnos! Tu mensaje fue enviado con éxito. 🐾')
            # PRG: redirigir para evitar reenvío de formulario al refrescar
            return redirect(reverse('contact'))

        except Exception as e:
            logger.exception("ERROR DE ENVÍO SMTP (MAILTRAP): %s", e)
            messages.error(request, "Ocurrió un error al enviar el mensaje. Inténtalo más tarde.")
            # En caso de error mostramos el mismo formulario con la data cargada

    # Renderizar el formulario (vacío o con errores)
    return render(request, "contact/contact.html", {'form': contact_form})
