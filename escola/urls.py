from django.urls import path
from . import views

urlpatterns = [
    path('professores/', views.cursos_por_professor, name='cursos_por_professor'),
    path('estudantes/',  views.cursos_por_estudante, name='cursos_por_estudante'),
]