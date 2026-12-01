from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Aluno
from .forms import AlunoForm
from django.views.decorators.http import require_POST

def inicio(request):
    contexto = {"nome_clube": "Evf Pagamentos"}
    return render(request, "alunos/inicio.html", contexto)

def lista_alunos(request):
    alunos = Aluno.objects.all()
    return render (request, "alunos/lista.html", {"alunos": alunos})

def cadastrar_aluno(request):
    if request.method == "POST":
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("lista_alunos")
    else:
        form = AlunoForm()

    return render(request, "alunos/form.html", {"form": form})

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

@require_POST
def alternar_ativo(request,pk):
    aluno = get_object_or_404(Aluno, pk=pk)
    aluno.ativo = not aluno.ativo
    aluno.save(update_fields=["ativo"])
    return redirect("lista_alunos")