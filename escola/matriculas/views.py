from django.shortcuts import render, redirect, get_object_or_404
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

def pesquisar(request):
    if request.method == 'GET':
        numero = request.GET.get('numero', '')
        matriculas = Matricula.objects.filter(numero__icontains = numero)
        return render(request, 'matriculas/pesquisar.html', {'matriculas':matriculas})

def atualizar(request, id):
    matricula = get_object_or_404(Matricula, id=id)
    if request.method == 'POST':
        matricula.numero = request.POST.get('numero')
        matricula.curso = request.POST.get('curso')
        matricula.situacao = request.POST.get('situacao')

        matricula.save()

        return redirect('pesquisar_matriculas')

    return render(request, 'matriculas/atualizar.html', {'matricula':matricula})

def excluir(request,id):
    matricula = get_object_or_404(Matricula, id=id)
    if request.method == 'POST':
        matricula.delete()
        return redirect('pesquisar_matriculas')

    return render(request, 'matriculas/excluir.html', {'matricula':matricula})