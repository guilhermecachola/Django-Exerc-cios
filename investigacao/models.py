from django.db import models

class Investigador(models.Model):
    nome = models.CharField(max_length=200)

    def __str__(self): return self.nome

class Projeto(models.Model):
    titulo      = models.CharField(max_length=300)
    resumo      = models.TextField()
    data_inicio = models.DateField()
    principal   = models.ForeignKey(Investigador, on_delete=models.CASCADE,
                                    related_name='projetos_principais')
    associados  = models.ManyToManyField(Investigador, blank=True,
                                         related_name='projetos_associados')
    def __str__(self): return self.titulo

class Entregavel(models.Model):
    TIPOS = [('artigo','Artigo'),('relatorio','Relatório'),('software','Software')]
    projeto      = models.ForeignKey(Projeto, on_delete=models.CASCADE,
                                     related_name='entregaveis')
    tipo         = models.CharField(max_length=50, choices=TIPOS)
    data_entrega = models.DateField()
    link         = models.URLField()

    def __str__(self): return f"{self.tipo} — {self.projeto}"