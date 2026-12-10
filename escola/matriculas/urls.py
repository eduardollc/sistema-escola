from django.urls import path
from . import views

urlpatterns = [
    path('cadastrar/', views.cadastrar, name='cadastrar_matricula'),
    path('lista/', views.lista, name='lista_matriculas'),
    path('pesquisar/', views.pesquisar, name='pesquisar_matriculas'),
    path('atualizar/<int:id>', views.atualizar, name='atualizar_matriculas'),
    path('excluir/<int:id>', views.excluir, name='excluir_matricula'),
]