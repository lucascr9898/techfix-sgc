from django.urls import path
from .views import RelatorioGraficoAPI

urlpatterns = [
    path('grafico/', RelatorioGraficoAPI.as_view(), name='api_relatorio_grafico'),
]
