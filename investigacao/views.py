from django.shortcuts import render, get_object_or_404
from .models import Projeto, Investigador

def projetos_view(request):
    projetos = Projeto.objects.select_related('principal')\
                              .prefetch_related('associados', 'entregaveis').all()
    return render(request, 'investigacao/projetos.html', {'projetos': projetos})

def investigador_view(request, id):
    inv = get_object_or_404(Investigador, pk=id)
    return render(request, 'investigacao/investigador.html', {'inv': inv})