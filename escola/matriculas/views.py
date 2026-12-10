from django.shortcuts import render, redirect
from alunos.models import Aluno
from .models import Matricula

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        aluno_id = request.POST['aluno_id']
        numero = request.POST['numero']
        curso = request.POST['curso']
        situacao = request.POST['situacao']

        matricula = Matricula(
            aluno_id=aluno_id,
            numero=numero,
            curso=curso,
            situacao=situacao
        )

        matricula.save()
        return redirect('cadastrar_matricula')

    alunos = Aluno.objects.all()
    return render(request, 'matriculas/cadastrar.html', {'alunos':alunos})

def lista(request):
    matriculas = Matricula.objects.all()
    return render(
        request,
        "matriculas/lista.html",
        {"matriculas": matriculas}
    )