from django.shortcuts import render, get_object_or_404, redirect
from .models import Professor

# Create your views here.
def cadastrar(request):
    if request.method == 'POST':
        nome = request.POST['nome']
        cpf = request.POST['cpf']
        email = request.POST['email']
        telefone = request.POST['telefone']

        professor = Professor(
            nome=nome,
            cpf=cpf,
            email=email,
            telefone=telefone
        )

        professor.save()

    return render(request, 'professores/cadastrar.html')

def lista(request):
    professor = Professor.objects.all()
    return render(
        request, 
        "professores/lista.html",
        {"professor":professor}

    )

def pesquisar(request):
    if request.method == 'GET':
        nome = request.GET.get('nome', '')
        professor = Professor.objects.filter(nome__icontains = nome)
        return render(request, 'professores/pesquisar.html', {'professor':professor})

def atualizar(request, id):
    professor = get_object_or_404(Professor, id=id)
    if request.method == 'POST':
        professor.nome = request.POST.get('nome')
        professor.cpf = request.POST.get('cpf')
        professor.email = request.POST.get('email')
        professor.telefone = request.POST.get('telefone')
        professor.save()

        return redirect('pesquisar_professores')

    return render(request, 'professores/atualizar.html', {'professor':professor})

def excluir(request,id):
    professor = get_object_or_404(Professor, id=id)
    if request.method == 'POST':
        professor.delete()
        return redirect('pesquisar_professores')

    return render(request, 'professores/excluir.html', {'professor':professor})