from django.urls import path
from . import views

urlpatterns = [
    path('projetos/',              views.projetos_view,     name='projetos'),
    path('investigador/<int:id>/', views.investigador_view, name='investigador'),
]