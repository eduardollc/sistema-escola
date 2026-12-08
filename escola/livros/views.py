from django.shortcuts import render, get_object_or_404, redirect
from .models import Livro
from django.db.models import Q

# Create your views here.

def cadastrar(request):
    if request.method == 'POST':
        titulo = request.POST['titulo']
        autor = request.POST['autor']
        isbn = request.POST['isbn']
        editora = request.POST['editora']
        ano = request.POST['ano']

        livro = Livro(
            titulo = titulo,
            autor = autor,
            isbn = isbn,
            editora = editora,
            ano = ano
        )

        livro.save()

    return render(request, 'livros/cadastrar.html')

def lista(request):
    livros = Livro.objects.all()
    return render(
        request,
        "livros/lista.html",
        {"livros": livros}
    )

def pesquisar(request):
    if request.method == 'GET':
        titulo = request.GET.get('titulo', '')
        livros = Livro.objects.filter(titulo__icontains = titulo)
        return render(request, 'livros/pesquisar.html', {'livros':livros})

def atualizar(request, id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.titulo = request.POST.get('titulo')
        livro.autor = request.POST.get('autor')
        livro.isbn = request.POST.get('isbn')
        livro.editora = request.POST.get('editora')
        livro.ano = request.POST.get('ano')

        livro.save()

        return redirect('livros/pesquisar_livros')

    return render(request, 'livros/atualizar.html', {'livro':livro})

def excluir(request,id):
    livro = get_object_or_404(Livro, id=id)
    if request.method == 'POST':
        livro.delete()
        return redirect('pesquisar_livros')

    return render(request, 'livros/excluir.html', {'livro':livro})

