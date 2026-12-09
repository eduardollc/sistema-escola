from django.db import models
from alunos.models import Aluno

# Create your models here.
class Matricula(models.Model):

    SITUACOES = [
        ('ATIVA', 'Ativa'),
        ('CANCELADA', 'Cancelada'),
        ('TRANCADA', 'Trancada'),
    ]

    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    numero = models.CharField(max_length=20, unique=True)
    curso = models.CharField(max_length=20, unique=True)
    data_maticula = models.DateField(auto_now_add=True)
    situacao = models.CharField(max_length=20, choices=SITUACOES, default='ATIVA')

    def __str__(self):
        return self.numero