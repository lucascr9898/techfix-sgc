from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views import View
from django.db import transaction
from django.db.models import Q
from .models import Venda, ItemVenda
from apps.clientes.models import Cliente
from apps.produtos.models import Produto
import json


class VendaListView(LoginRequiredMixin, View):
    def get(self, request):
        q = request.GET.get('q', '')
        vendas = Venda.objects.select_related('cliente', 'usuario').all()
        if q:
            vendas = vendas.filter(Q(cliente__nome__icontains=q) | Q(pk__icontains=q))
        return render(request, 'vendas/lista.html', {'vendas': vendas, 'q': q})


class VendaCreateView(LoginRequiredMixin, View):
    def get(self, request):
        clientes = Cliente.objects.all()
        produtos = Produto.objects.filter(quantidade_estoque__gt=0)
        return render(request, 'vendas/form.html', {'clientes': clientes, 'produtos': produtos})

    def post(self, request):
        cliente_id = request.POST.get('cliente_id')
        itens_json = request.POST.get('itens_json', '[]')
        observacoes = request.POST.get('observacoes', '')

        try:
            itens = json.loads(itens_json)
        except json.JSONDecodeError:
            messages.error(request, 'Dados inválidos.')
            return redirect('venda_nova')

        if not itens:
            messages.error(request, 'A venda deve ter pelo menos um item.')
            return redirect('venda_nova')

        cliente = get_object_or_404(Cliente, pk=cliente_id)

        with transaction.atomic():
            venda = Venda.objects.create(
                cliente=cliente,
                usuario=request.user,
                observacoes=observacoes,
            )
            for item in itens:
                produto = get_object_or_404(Produto, pk=item['produto_id'])
                quantidade = int(item['quantidade'])
                if not produto.disponivel(quantidade):
                    messages.error(request, f'Estoque insuficiente para {produto.nome}.')
                    venda.delete()
                    return redirect('venda_nova')
                ItemVenda.objects.create(
                    venda=venda,
                    produto=produto,
                    quantidade=quantidade,
                    preco_unitario=produto.preco,
                )
                produto.quantidade_estoque -= quantidade
                produto.save()
            venda.calcular_total()

        messages.success(request, f'Venda #{venda.pk} registrada com sucesso!')
        return redirect('venda_detalhe', pk=venda.pk)


class VendaDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        venda = get_object_or_404(Venda.objects.select_related('cliente', 'usuario').prefetch_related('itens__produto'), pk=pk)
        return render(request, 'vendas/detalhe.html', {'venda': venda})
