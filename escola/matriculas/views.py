from django.shortcuts import render, redirect, get_object_or_404
from alunos.models import Aluno
from .models import Matricula
from disciplinas.models import Disciplina, MatriculaDisciplina

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        aluno_id = request.POST['aluno_id']
        numero = request.POST['numero']
        curso = request.POST['curso']
        situacao = request.POST['situacao']

        disciplinas = request.POST.getlist('disciplinas')

        matricula = Matricula(
            aluno_id=aluno_id,
            numero=numero,
            curso=curso,
            situacao=situacao
        )

        matricula.save()
        

        for disciplina_id in disciplinas:
            MatriculaDisciplina.objects.create(
                matricula=matricula,
                disciplina_id=disciplina_id
            )

        return redirect('cadastrar_matricula')

    alunos = Aluno.objects.all()
    disciplinas = Disciplina.objects.all()
    return render(request, 'matriculas/cadastrar.html', {'alunos':alunos, 'disciplinas':disciplinas})

def lista(request):
    matriculas = Matricula.objects.all()
    return render(request, 'matriculas/lista.html', {"matriculas": matriculas})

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

        disciplinas = request.POST.getlist('disciplinas')

        MatriculaDisciplina.objects.filter(matricula=matricula).delete()

        for disciplina_id in disciplinas:
            MatriculaDisciplina.objects.create(
                matricula=matricula,
                disciplina_id=disciplina_id
            )

        return redirect('pesquisar_matriculas')

    alunos = Aluno.objects.all()
    disciplinas = Disciplina.objects.all()

    disciplinas_selecionadas = list(MatriculaDisciplina.objects.filter(matricula=matricula).values_list('disciplina_id', flat=True))

    return render(request, 'matriculas/atualizar.html', {
        'matricula': matricula,
        'alunos': alunos,
        'disciplinas': disciplinas,
        'disciplinas_selecionadas': disciplinas_selecionadas
    })

def excluir(request,id):
    matricula = get_object_or_404(Matricula, id=id)
    if request.method == 'POST':
        matricula.delete()
        return redirect('pesquisar_matriculas')

    return render(request, 'matriculas/excluir.html', {'matricula':matricula})