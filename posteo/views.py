# posteo/views.py
from django.shortcuts import render
from .models import Noticia
from django.core.paginator import Paginator
from django.db.models import Q

def lista_noticias(request):
    noticias_list = Noticia.objects.all().order_by('-created')

    # FILTROS desde query params
    q = request.GET.get('q', '').strip()
    year = request.GET.get('year', '').strip()

    if q:
        noticias_list = noticias_list.filter(Q(titulo__icontains=q) | Q(detalle__icontains=q))
    if year.isdigit():
        noticias_list = noticias_list.filter(created__year=int(year))

    paginator = Paginator(noticias_list, 2)  # 2 noticias por página
    page_number = request.GET.get('page')
    noticias = paginator.get_page(page_number)
    return render(request, 'posteo/noticias.html', {'noticias': noticias, 'q': q, 'year': year})

