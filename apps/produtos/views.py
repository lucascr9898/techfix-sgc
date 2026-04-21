from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views import View
from django.db.models import Q
from .models import Produto
from decimal import Decimal, InvalidOperation


class ProdutoListView(LoginRequiredMixin, View):
    def get(self, request):
        q = request.GET.get('q', '')
        produtos = Produto.objects.all()
        if q:
            produtos = produtos.filter(Q(nome__icontains=q) | Q(descricao__icontains=q))
        return render(request, 'produtos/lista.html', {'produtos': produtos, 'q': q})


class ProdutoCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'produtos/form.html', {'titulo': 'Novo Produto', 'categorias': Produto.CATEGORIA_CHOICES})

    def post(self, request):
        data = request.POST
        try:
            preco = Decimal(data['preco'].replace(',', '.'))
            if preco < 0:
                raise ValueError
        except (InvalidOperation, ValueError):
            messages.error(request, 'Preço inválido. Deve ser um valor positivo.')
            return render(request, 'produtos/form.html', {'titulo': 'Novo Produto', 'categorias': Produto.CATEGORIA_CHOICES, 'data': data})
        Produto.objects.create(
            nome=data['nome'],
            descricao=data.get('descricao', ''),
            preco=preco,
            quantidade_estoque=int(data.get('quantidade_estoque', 0)),
            estoque_minimo=int(data.get('estoque_minimo', 5)),
            categoria=data.get('categoria', 'OUTRO'),
        )
        messages.success(request, 'Produto cadastrado com sucesso!')
        return redirect('produto_lista')


class ProdutoEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        produto = get_object_or_404(Produto, pk=pk)
        return render(request, 'produtos/form.html', {'titulo': 'Editar Produto', 'produto': produto, 'categorias': Produto.CATEGORIA_CHOICES})

    def post(self, request, pk):
        produto = get_object_or_404(Produto, pk=pk)
        data = request.POST
        try:
            preco = Decimal(data['preco'].replace(',', '.'))
            if preco < 0:
                raise ValueError
        except (InvalidOperation, ValueError):
            messages.error(request, 'Preço inválido.')
            return render(request, 'produtos/form.html', {'titulo': 'Editar Produto', 'produto': produto, 'categorias': Produto.CATEGORIA_CHOICES})
        produto.nome = data['nome']
        produto.descricao = data.get('descricao', '')
        produto.preco = preco
        produto.quantidade_estoque = int(data.get('quantidade_estoque', 0))
        produto.estoque_minimo = int(data.get('estoque_minimo', 5))
        produto.categoria = data.get('categoria', 'OUTRO')
        produto.save()
        messages.success(request, 'Produto atualizado com sucesso!')
        return redirect('produto_lista')


class ProdutoDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        produto = get_object_or_404(Produto, pk=pk)
        produto.delete()
        messages.success(request, 'Produto removido com sucesso!')
        return redirect('produto_lista')
