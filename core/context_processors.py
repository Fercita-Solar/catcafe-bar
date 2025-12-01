
def site_info(request):
    """
    Procesador simple que añade información de la app al contexto:
    - SITE_NAME (para mostrar en las plantillas)
    - FOOTER_YEAR (año actual)
    """
    import datetime
    return {
        'SITE_NAME': 'Cat Café Michimar',
        'FOOTER_YEAR': datetime.datetime.now().year,
    }
