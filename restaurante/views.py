from django.shortcuts import render, get_object_or_404
from .models import Restaurante, Cliente

def restaurante_view(request, id):
    rest    = get_object_or_404(Restaurante, pk=id)
    reservas = rest.reservas.select_related('cliente').order_by('data', 'hora')
    pratos   = rest.pratos.all()
    return render(request, 'restaurante/restaurante.html',
                  {'rest': rest, 'reservas': reservas, 'pratos': pratos})

def cliente_view(request, id):
    cliente  = get_object_or_404(Cliente, pk=id)
    reservas = cliente.reservas.select_related('restaurante').order_by('-data')
    return render(request, 'restaurante/cliente.html',
                  {'cliente': cliente, 'reservas': reservas})