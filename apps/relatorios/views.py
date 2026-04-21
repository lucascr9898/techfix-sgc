from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.http import JsonResponse
from django.db.models import Sum, Count
from django.db.models.functions import TruncMonth
from apps.vendas.models import Venda
from apps.clientes.models import Cliente
from apps.produtos.models import Produto
from datetime import date
import json


class RelatorioView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'relatorios/index.html')


class RelatorioPeriodoView(LoginRequiredMixin, View):
    def get(self, request):
        data_inicio = request.GET.get('data_inicio', '')
        data_fim = request.GET.get('data_fim', '')
        vendas = Venda.objects.select_related('cliente', 'usuario').all()
        if data_inicio:
            vendas = vendas.filter(data__date__gte=data_inicio)
        if data_fim:
            vendas = vendas.filter(data__date__lte=data_fim)
        total = vendas.aggregate(total=Sum('valor_total'))['total'] or 0
        context = {
            'vendas': vendas,
            'total': total,
            'data_inicio': data_inicio,
            'data_fim': data_fim,
            'quantidade': vendas.count(),
        }
        return render(request, 'relatorios/periodo.html', context)


class RelatorioClienteView(LoginRequiredMixin, View):
    def get(self, request):
        cliente_id = request.GET.get('cliente_id', '')
        clientes = Cliente.objects.all()
        vendas = []
        cliente_selecionado = None
        total = 0
        if cliente_id:
            try:
                cliente_selecionado = Cliente.objects.get(pk=cliente_id)
                vendas = Venda.objects.filter(cliente=cliente_selecionado).select_related('usuario').prefetch_related('itens__produto')
                total = vendas.aggregate(total=Sum('valor_total'))['total'] or 0
            except Cliente.DoesNotExist:
                pass
        return render(request, 'relatorios/cliente.html', {
            'clientes': clientes,
            'vendas': vendas,
            'cliente_selecionado': cliente_selecionado,
            'total': total,
        })


class RelatorioGraficoAPI(LoginRequiredMixin, View):
    def get(self, request):
        ano = request.GET.get('ano', date.today().year)
        vendas_mes = (
            Venda.objects
            .filter(data__year=ano)
            .annotate(mes=TruncMonth('data'))
            .values('mes')
            .annotate(total=Sum('valor_total'), quantidade=Count('id'))
            .order_by('mes')
        )
        meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
        dados = {m: {'total': 0, 'quantidade': 0} for m in range(1, 13)}
        for v in vendas_mes:
            dados[v['mes'].month] = {'total': float(v['total']), 'quantidade': v['quantidade']}
        return JsonResponse({
            'labels': meses,
            'totais': [dados[m]['total'] for m in range(1, 13)],
            'quantidades': [dados[m]['quantidade'] for m in range(1, 13)],
            'ano': ano,
        })
