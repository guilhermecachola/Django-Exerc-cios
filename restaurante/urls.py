from django.urls import path
from . import views

urlpatterns = [
    path('restaurante/<int:id>/', views.restaurante_view, name='restaurante'),
    path('cliente/<int:id>/',     views.cliente_view,     name='cliente'),
]