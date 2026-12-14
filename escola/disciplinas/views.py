from django.shortcuts import render, redirect, get_object_or_404
from .models import Disciplina
from professor.models import Professor

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        professor_id = request.POST['professor_id']
        nome = request.POST['nome']
        carga_horaria = request.POST['carga_horaria']
        descricao = request.POST['descricao']

        disciplina = Disciplina(
            professor_id=professor_id,
            nome=nome,
            carga_horaria=carga_horaria,
            descricao=descricao
        )

        disciplina.save()
        return redirect('cadastrar_disciplina')

    professor = Professor.objects.all()
    return render(request, 'disciplinas/cadastrar.html', {'professor':professor})

def lista(request):
    disciplinas = Disciplina.objects.all()
    return render(request, 'disciplinas/lista.html', {'disciplinas':disciplinas})

def pesquisar(request):
    if request.method == 'GET':
        nome = request.GET.get('nome', '')
        disciplinas = Disciplina.objects.filter(nome__icontains = nome)
        return render(request, 'disciplinas/pesquisar.html', {'disciplinas':disciplinas})

def atualizar(request, id):
    disciplina =  get_object_or_404(Disciplina, id=id)
    if request.method == 'POST':
        disciplina.professor_id = request.POST.get('professor_id')
        disciplina.nome = request.POST.get('nome')
        disciplina.carga_horaria = request.POST.get('carga_horaria')
        disciplina.descricao = request.POST.get('descricao')

        disciplina.save()

        return redirect('pesquisar_disciplinas')

    professores = Professor.objects.all()

    return render(request, 'disciplinas/atualizar.html', {'disciplina':disciplina, 'professores':professores})

def excluir(request,id):
    disciplina = get_object_or_404(Disciplina, id=id)
    if request.method == 'POST':
        disciplina.delete()
        return redirect('pesquisar_disciplinas')

    return render(request, 'disciplinas/excluir.html', {'disciplina':disciplina})
