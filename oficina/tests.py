from rest_framework import status
from rest_framework.test import APITestCase

from .models import Agendamento, Servico


class AgendamentoApiTests(APITestCase):
    def setUp(self):
        self.servico = Servico.objects.create(
            titulo="Freios", descricao="Revisão de freios", categoria="SAFETY"
        )
        self.dados = {
            "nome_cliente": "Carlos Silva",
            "telefone": "(51) 90000-0000",
            "servico": self.servico.id,
            "data_agendamento": "2026-12-25",
            "observacao": "Barulho ao frear",
        }

    def criar(self):
        return self.client.post("/api/agendamentos/", self.dados, format="json")

    def test_cadastrar_retorna_201(self):
        resp = self.criar()
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(resp.data["status"], "pendente")
        self.assertEqual(resp.data["servico_titulo"], "Freios")

    def test_consultar_todos(self):
        self.criar()
        resp = self.client.get("/api/agendamentos/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.data), 1)

    def test_consultar_por_id(self):
        novo = self.criar().data["id"]
        resp = self.client.get(f"/api/agendamentos/{novo}/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.data["nome_cliente"], "Carlos Silva")

    def test_consultar_id_inexistente_retorna_404(self):
        self.assertEqual(self.client.get("/api/agendamentos/999/").status_code, 404)

    def test_atualizar(self):
        novo = self.criar().data["id"]
        self.dados["status"] = "confirmado"
        resp = self.client.put(f"/api/agendamentos/{novo}/", self.dados, format="json")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(Agendamento.objects.get(id=novo).status, "confirmado")

    def test_excluir(self):
        novo = self.criar().data["id"]
        self.assertEqual(self.client.delete(f"/api/agendamentos/{novo}/").status_code, 204)
        self.assertEqual(self.client.get(f"/api/agendamentos/{novo}/").status_code, 404)

    def test_servico_inexistente_retorna_400(self):
        self.dados["servico"] = 999
        self.assertEqual(self.criar().status_code, 400)

    def test_campo_obrigatorio_retorna_400(self):
        del self.dados["nome_cliente"]
        self.assertEqual(self.criar().status_code, 400)

    def test_status_invalido_retorna_400(self):
        self.dados["status"] = "inventado"
        self.assertEqual(self.criar().status_code, 400)

    def test_data_invalida_retorna_400(self):
        self.dados["data_agendamento"] = "25/12/2026"
        self.assertEqual(self.criar().status_code, 400)
        
    def test_patch_nao_permitido(self):
        novo = self.criar().data["id"]
        resp = self.client.patch(f"/api/agendamentos/{novo}/", {"status": "confirmado"}, format="json")
        self.assertEqual(resp.status_code, 405)
        
    def test_filtro_por_status(self):
        self.criar()
        self.dados["status"] = "confirmado"
        self.criar()
        resp = self.client.get("/api/agendamentos/?status=confirmado")
        self.assertEqual(len(resp.data), 1)


class ServicoApiTests(APITestCase):
    def test_crud_completo(self):
        corpo = {"titulo": "Alinhamento", "descricao": "Alinhamento 3D", "categoria": "CONTROL"}
        criado = self.client.post("/api/servicos/", corpo, format="json")
        self.assertEqual(criado.status_code, 201)
        sid = criado.data["id"]

        self.assertEqual(self.client.get("/api/servicos/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/servicos/{sid}/").status_code, 200)

        corpo["titulo"] = "Alinhamento e balanceamento"
        self.assertEqual(
            self.client.put(f"/api/servicos/{sid}/", corpo, format="json").status_code, 200
        )
        self.assertEqual(self.client.delete(f"/api/servicos/{sid}/").status_code, 204)

    def test_excluir_servico_em_uso_retorna_409(self):
        servico = Servico.objects.create(titulo="Freios", descricao="x")
        Agendamento.objects.create(
            nome_cliente="A", telefone="1", servico=servico, data_agendamento="2026-12-25"
        )
        resp = self.client.delete(f"/api/servicos/{servico.id}/")
        self.assertEqual(resp.status_code, 409)
        self.assertTrue(Servico.objects.filter(id=servico.id).exists())
