from django.db import models

class Restaurante(models.Model):
    nome        = models.CharField(max_length=200)
    localizacao = models.CharField(max_length=300)
    capacidade  = models.IntegerField()

    def __str__(self): return self.nome

class Prato(models.Model):
    restaurante = models.ForeignKey(Restaurante, on_delete=models.CASCADE,
                                    related_name='pratos')
    nome  = models.CharField(max_length=200)
    preco = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self): return self.nome

class Cliente(models.Model):
    nome = models.CharField(max_length=200)

    def __str__(self): return self.nome

class Reserva(models.Model):
    restaurante = models.ForeignKey(Restaurante, on_delete=models.CASCADE,
                                    related_name='reservas')
    cliente     = models.ForeignKey(Cliente, on_delete=models.CASCADE,
                                    related_name='reservas')
    data        = models.DateField()
    hora        = models.TimeField()
    num_pessoas = models.IntegerField()

    def __str__(self): return f"{self.cliente} — {self.restaurante} {self.data}"