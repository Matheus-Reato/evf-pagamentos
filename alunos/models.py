from django.db import models
from datetime import date
from django.contrib.auth.models import User

class Aluno(models.Model):
    nome_completo= models.CharField(max_length=100)
    telefone= models.CharField(max_length=20, blank=True)
    email= models.EmailField(blank=True, verbose_name="E-mail")
    cpf= models.CharField(max_length=14, blank=True, verbose_name="CPF")
    data_nascimento= models.DateField(null=True, blank=True)
    data_entrada= models.DateField(default=date.today)
    ativo= models.BooleanField(default=True)

    usuario = models.OneToOneField(
        User, null=True, blank=True, on_delete=models.SET_NULL, related_name="aluno"
    )

    precisa_trocar_senha = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome_completo"]

    def __str__(self):
        return self.nome_completo
