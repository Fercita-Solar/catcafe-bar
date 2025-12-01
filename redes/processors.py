from .models import RedesSociales

def ctx_dict(request):
    """Context processor que agrega las redes sociales al contexto y crea variables globales."""
    ctx = {}
    
    # Agregar redes sociales al contexto
    ctx['social_networks'] = RedesSociales.objects.all()
    
    # Crear variables globales con las claves definidas en RedesSociales.key
    links = RedesSociales.objects.all()
    for l in links:
        ctx[l.key] = l.url  # Asegúrate de que 'key' sea un campo en tu modelo RedesSociales
    
    return ctx