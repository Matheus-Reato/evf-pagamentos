from django.test import TestCase
from django.urls import reverse

from .forms import AlunoForm
from .models import Aluno
from django.contrib.auth.models import User

class AlunoModelTest(TestCase):
    def test_str_retorna_nome_completo(self):
        aluno = Aluno.objects.create(nome_completo="Maria Silva")
        self.assertEqual(str(aluno), "Maria Silva")

    def test_aluno_novo_comeca_ativo(self):
        aluno = Aluno.objects.create(nome_completo="Maria Silva")
        self.assertTrue(aluno.ativo)

class AlunoFormTest(TestCase):
    def test_telefone_com_mascara_e_salvo_so_com_numeros(self):
        form = AlunoForm(data={
            "nome_completo": "Maria Silva",
            "telefone": "(54) 99999-0000",
            "data_entrada": "2026-11-25",
        })
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["telefone"], "54999990000")

    def test_telefone_sem_ddd_e_invalido(self):
        form = AlunoForm(data={
            "nome_completo": "Maria Silva",
            "telefone": "99999-0000",
            "data_entrada": "2026-11-25",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("telefone", form.errors)

    def test_cpf_incompleto_e_invalido(self):
        form = AlunoForm(data={
            "nome_completo": "Maria Silva",
            "cpf": "123.456.789",
            "data_entrada": "2026-11-25",
        })
        self.assertFalse(form.is_valid())
        self.assertIn("cpf", form.errors)

    def test_nome_e_obrigatorio(self):
        form = AlunoForm(data={"data_entrada": "2026-11-25"})
        self.assertFalse(form.is_valid())
        self.assertIn("nome_completo", form.errors)


class AlunoViewsTest(TestCase):
    def setUp(self):
            self.usuario = User.objects.create_user("teste", password="senha-teste")
            self.client.force_login(self.usuario)
            self.aluno = Aluno.objects.create(nome_completo="Maria Silva")
    
    def test_lista_exige_login(self):
        self.client.logout()
        resposta = self.client.get(reverse("lista_alunos"))
        self.assertRedirects(resposta, f"{reverse('login')}?next={reverse('lista_alunos')}")

    def test_lista_mostra_alunos(self):
        resposta = self.client.get(reverse("lista_alunos"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Maria Silva")

    def test_cadastrar_cria_aluno_e_redireciona(self):
        resposta = self.client.post(reverse("cadastrar_aluno"), {
            "nome_completo": "João Souza",
            "data_entrada": "2026-11-25",
            "ativo": "on",
        })
        self.assertRedirects(resposta, reverse("lista_alunos"))
        self.assertTrue(Aluno.objects.filter(nome_completo="João Souza").exists())

    def test_editar_aluno_inexistente_retorna_404(self):
        resposta = self.client.get(reverse("editar_aluno", args=[999]))
        self.assertEqual(resposta.status_code, 404)

    def test_alternar_ativo_desativa_o_aluno(self):
        self.client.post(reverse("alternar_ativo", args=[self.aluno.pk]))
        self.aluno.refresh_from_db()
        self.assertFalse(self.aluno.ativo)

    def test_alternar_ativo_nao_aceita_get(self):
        resposta = self.client.get(reverse("alternar_ativo", args=[self.aluno.pk]))
        self.assertEqual(resposta.status_code, 405)
        self.aluno.refresh_from_db()
        self.assertTrue(self.aluno.ativo)