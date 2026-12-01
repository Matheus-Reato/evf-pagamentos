from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("lista/", views.lista_alunos, name="lista_alunos"),
    path("novo/", views.cadastrar_aluno, name="cadastrar_aluno"),
    path("<int:pk>/editar/", views.editar_aluno, name="editar_aluno"),
    path("<int:pk>/alternar-ativo/", views.alternar_ativo, name="alternar_ativo"),
]