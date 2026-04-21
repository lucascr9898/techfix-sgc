from django.urls import path
from . import views

urlpatterns = [
    path('', views.RelatorioView.as_view(), name='relatorio_index'),
    path('periodo/', views.RelatorioPeriodoView.as_view(), name='relatorio_periodo'),
    path('cliente/', views.RelatorioClienteView.as_view(), name='relatorio_cliente'),
    path('grafico/', views.RelatorioGraficoAPI.as_view(), name='relatorio_grafico'),
]
