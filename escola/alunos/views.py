from django.shortcuts import render, get_object_or_404, redirect
from .models import Aluno
from django.db.models import Q

# Create your views here.

def cadastrar(request):
    if request.method == 'POST':
        matricula = request.POST['matricula']
        nome = request.POST['nome']
        cpf = request.POST['cpf']
        idade = request.POST['idade']
        email = request.POST['email']
        telefone = request.POST['telefone']
        endereco =  request.POST['endereco']

        aluno = Aluno(
            matricula=matricula,
            nome=nome,
            cpf=cpf,
            idade=idade,
            email=email,
            telefone=telefone,
            endereco=endereco
        )

        aluno.save()

    return render(request, 'alunos/cadastrar.html')

def lista(request):
    alunos = Aluno.objects.all()
    return render(
        request,
        "alunos/lista.html",
        {"alunos": alunos}
    )

def pesquisar(request):
    if request.method == 'GET':
        nome = request.GET.get('nome', '')
        alunos = Aluno.objects.filter(nome__icontains = nome)
        return render(request, 'alunos/pesquisar.html', {'alunos':alunos})

def atualizar(request, id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        aluno.matricula = request.POST.get('matricula')
        aluno.nome = request.POST.get('nome')
        aluno.cpf = request.POST.get('cpf')
        aluno.idade = request.POST.get('idade')
        aluno.email = request.POST.get('email')
        aluno.telefone = request.POST.get('telefone')
        aluno.endereco = request.POST.get('endereco')
        aluno.save()

        return redirect('alunos/pesquisar/')

    return render(request, 'alunos/atualizar.html', {'aluno':aluno})

def excluir(request,id):
    aluno = get_object_or_404(Aluno, id=id)
    if request.method == 'POST':
        aluno.delete()
        return redirect('alunos/pesquisar.html/')

    return render(request, 'alunos/excluir.html', {'aluno':aluno})
