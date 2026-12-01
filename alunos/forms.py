from django import forms
from .models import Aluno
import re
class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ["nome_completo", "telefone", "email", "cpf", "data_nascimento", "ativo", "data_entrada"]
        widgets = {
            "data_nascimento": forms.DateInput(
                            attrs={"type": "date"}, format="%Y-%m-%d"
                        ),

            "data_entrada": forms.DateInput(
                attrs={"type": "date"}, format="%Y-%m-%d"
            ),
        }

    def clean_telefone(self):
        telefone = re.sub(r"\D", "", self.cleaned_data["telefone"])
        if telefone and len(telefone) not in (10, 11):
            raise forms.ValidationError("Informe o DDD e o número completo.")
        return telefone

    def clean_cpf(self):
        cpf = re.sub(r"\D", "", self.cleaned_data["cpf"])
        if cpf and len(cpf) != 11:
            raise forms.ValidationError("O CPF deve ter 11 dígitos.")
        return cpf