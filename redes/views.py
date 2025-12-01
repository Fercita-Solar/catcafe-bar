from django.shortcuts import render

def redes_list(request):
    return render(request, 'redes/redes_list.html')