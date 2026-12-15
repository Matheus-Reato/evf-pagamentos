from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Aluno
from .forms import AlunoForm
from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.contrib.auth.models import User

# sem 0/O, 1/l/I, para não confundir quem digita
CARACTERES_SENHA = "abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789"

@login_required
def inicio(request):
    contexto = {"nome_clube": "Evf Pagamentos"}
    return render(request, "alunos/inicio.html", contexto)

@login_required
def lista_alunos(request):
    alunos = Aluno.objects.all()
    return render (request, "alunos/lista.html", {"alunos": alunos})

@login_required
def cadastrar_aluno(request):
    if request.method == "POST":
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_alunos")
    else:
        form = AlunoForm()

    return render(request, "alunos/form.html", {"form": form})

@login_required
def editar_aluno(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    if request.method == "POST":
        form = AlunoForm(request.POST, instance=aluno)
        if form.is_valid():
            form.save()
            return redirect("lista_alunos")
    else:
        form = AlunoForm(instance=aluno)
    return render(request, "alunos/form.html", {"form": form, "aluno": aluno})

@login_required
@require_POST
def alternar_ativo(request,pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    aluno.ativo = not aluno.ativo
    aluno.save(update_fields=["ativo"])
    return redirect("lista_alunos")

@login_required
@require_POST
def criar_acesso(request, pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    if not aluno.cpf:
        messages.error(request, "Cadastre o CPF do aluno antes de criar o acesso.")
        return redirect("editar_aluno", pk=aluno.pk)

    senha = get_random_string(8, CARACTERES_SENHA)

    if aluno.usuario:
        aluno.usuario.set_password(senha)
        aluno.usuario.save()
    else:
        if User.objects.filter(username=aluno.cpf).exists():
            messages.error(request, "Já existe um acesso com este CPF.")
            return redirect("lista_alunos")
        aluno.usuario = User.objects.create_user(
            username=aluno.cpf, password=senha, email=aluno.email
        )

    aluno.precisa_trocar_senha = True
    aluno.save(update_fields=["usuario", "precisa_trocar_senha"])

    request.session["senha_temporaria"] = {"aluno": aluno.pk, "senha": senha}
    return redirect("acesso_criado", pk=aluno.pk)

@login_required
def acesso_criado(request,pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    dados = request.session.pop("senha_temporaria", None)
    senha = dados["senha"] if dados and dados ["aluno"] == aluno.pk else None
    return render(request, "alunos/acesso_criado.html", {"aluno": aluno, "senha": senha, "email_enviado": False})