from django.db import models
from professor.models import Professor
from matriculas.models import Matricula

# Informações.
#blank=True: Permite deixar o campo vazio no formulário.

# Create your models here.
class Disciplina(models.Model):
    professor = models.ForeignKey(Professor, on_delete=models.SET_NULL, null=True, blank=True)
    nome = models.CharField(max_length=20, unique=True)
    carga_horaria = models.IntegerField()
    descricao = models.TextField()

    def __str__(self):
        return self.nome

class MatriculaDisciplina(models.Model):
    matricula = models.ForeignKey(Matricula, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)