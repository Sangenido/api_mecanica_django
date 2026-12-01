from rest_framework import serializers

from .models import Agendamento, Servico


class ServicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Servico
        fields = ["id", "titulo", "descricao", "categoria"]


class AgendamentoSerializer(serializers.ModelSerializer):
    servico_titulo = serializers.CharField(source="servico.titulo", read_only=True)

    class Meta:
        model = Agendamento
        fields = [
            "id",
            "nome_cliente",
            "telefone",
            "servico",
            "servico_titulo",
            "data_agendamento",
            "status",
            "observacao",
        ]
