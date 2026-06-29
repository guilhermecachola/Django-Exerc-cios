from django.db import models

class Professor(models.Model):
    nome   = models.CharField(max_length=200)
    idioma = models.CharField(max_length=100)

    def __str__(self): return self.nome

class Curso(models.Model):
    nome      = models.CharField(max_length=200)
    nivel     = models.CharField(max_length=50)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE,
                                  related_name='cursos')
    estudantes = models.ManyToManyField('Estudante', blank=True,
                                        related_name='cursos')
    def __str__(self): return f"{self.nome} ({self.nivel})"

class Estudante(models.Model):
    nome = models.CharField(max_length=200)

    def __str__(self): return self.nome