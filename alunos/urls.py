from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("lista/", views.lista_alunos, name="lista_alunos"),
    path("novo/", views.cadastrar_aluno, name="cadastrar_aluno"),
    path("<int:pk>/editar/", views.editar_aluno, name="editar_aluno"),
    path("<int:pk>/alternar-ativo/", views.alternar_ativo, name="alternar_ativo"),
    path("<int:pk>/criar-acesso/", views.criar_acesso, name="criar_acesso"),
    path("<int:pk>/acesso/", views.acesso_criado, name="acesso_criado"),
]