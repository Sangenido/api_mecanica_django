from django.db import models


class Servico(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    categoria = models.CharField(max_length=100, blank=True)

    class Meta:
        db_table = "servicos"
        ordering = ["id"]

    def __str__(self):
        return self.titulo


class Agendamento(models.Model):
    class Status(models.TextChoices):
        PENDENTE = "pendente", "Pendente"
        CONFIRMADO = "confirmado", "Confirmado"
        CANCELADO = "cancelado", "Cancelado"
        CONCLUIDO = "concluido", "Concluído"

    nome_cliente = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20)
    servico = models.ForeignKey(
        Servico, on_delete=models.PROTECT, related_name="agendamentos"
    )
    data_agendamento = models.DateField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDENTE
    )
    observacao = models.TextField(blank=True, null=True)

    class Meta:
        db_table = "agendamentos"
        ordering = ["data_agendamento", "id"]

    def __str__(self):
        return f"{self.nome_cliente} - {self.data_agendamento}"
