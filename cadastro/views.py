from django.shortcuts import render


def paginaExterna(request):
    return render(request, 'cadastro/pagina.html')
