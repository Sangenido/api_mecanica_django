from rest_framework.routers import DefaultRouter

from .views import AgendamentoViewSet, ServicoViewSet

router = DefaultRouter()
router.register("servicos", ServicoViewSet, basename="servico")
router.register("agendamentos", AgendamentoViewSet, basename="agendamento")

urlpatterns = router.urls
