from django.contrib import admin

from .models import Agendamento, Servico


@admin.register(Servico)
class ServicoAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "categoria")


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ("id", "nome_cliente", "servico", "data_agendamento", "status")
    list_filter = ("status",)
