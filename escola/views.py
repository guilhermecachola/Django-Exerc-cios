from django.shortcuts import render
from .models import Professor, Estudante

def cursos_por_professor(request):
    professores = Professor.objects.prefetch_related('cursos__estudantes').all()
    return render(request, 'escola/por_professor.html', {'professores': professores})

def cursos_por_estudante(request):
    estudantes = Estudante.objects.prefetch_related('cursos__professor').all()
    return render(request, 'escola/por_estudante.html', {'estudantes': estudantes})