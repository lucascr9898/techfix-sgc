from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.contrib import messages
from apps.vendas.models import Venda
from apps.clientes.models import Cliente
from apps.produtos.models import Produto
from django.db.models import Sum
from django.utils import timezone
from datetime import timedelta


class LoginView(View):
    def get(self, request):
        if request.user.is_authenticated:
            return redirect('dashboard')
        return render(request, 'auth/login.html')

    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        messages.error(request, 'Usuário ou senha inválidos.')
        return render(request, 'auth/login.html')


class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('login')


class DashboardView(LoginRequiredMixin, View):
    def get(self, request):
        hoje = timezone.now().date()
        trinta_dias = hoje - timedelta(days=30)
        total_clientes = Cliente.objects.count()
        total_produtos = Produto.objects.count()
        vendas_mes = Venda.objects.filter(data__date__gte=trinta_dias)
        faturamento_mes = vendas_mes.aggregate(total=Sum('valor_total'))['total'] or 0
        qtd_vendas_mes = vendas_mes.count()
        produtos_baixo_estoque = Produto.objects.filter(quantidade_estoque__lte=5)
        ultimas_vendas = Venda.objects.select_related('cliente', 'usuario').order_by('-data')[:5]
        context = {
            'total_clientes': total_clientes,
            'total_produtos': total_produtos,
            'faturamento_mes': faturamento_mes,
            'qtd_vendas_mes': qtd_vendas_mes,
            'produtos_baixo_estoque': produtos_baixo_estoque,
            'ultimas_vendas': ultimas_vendas,
        }
        return render(request, 'dashboard.html', context)
