from django.db.models import ProtectedError
from django.shortcuts import render
from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework import status, viewsets
from rest_framework.response import Response

from .models import Agendamento, Servico
from .serializers import AgendamentoSerializer, ServicoSerializer


@extend_schema(tags=["Serviços"])
class ServicoViewSet(viewsets.ModelViewSet):
    """CRUD de serviços da oficina."""

    queryset = Servico.objects.all()
    serializer_class = ServicoSerializer
    http_method_names = ["get", "post", "put", "delete"]
    
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"erro": "Serviço em uso por agendamentos e não pode ser excluído."},
                status=status.HTTP_409_CONFLICT,
            )


@extend_schema(tags=["Agendamentos"])
@extend_schema_view(
    list=extend_schema(
        parameters=[
            OpenApiParameter("status", str, description="Filtra por status (ex.: pendente)")
        ]
    )
)
class AgendamentoViewSet(viewsets.ModelViewSet):
    """CRUD de agendamentos da oficina."""

    serializer_class = AgendamentoSerializer
    http_method_names = ["get", "post", "put", "delete"]
    
    def get_queryset(self):
        queryset = Agendamento.objects.select_related("servico")
        status_filtro = self.request.query_params.get("status")
        if status_filtro:
            queryset = queryset.filter(status=status_filtro)
        return queryset


def index(request):
    """Página simples que consome a API e exibe os dados."""
    return render(request, "oficina/index.html")
