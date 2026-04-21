from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views import View
from django.db.models import Q
from .models import Cliente
import re


def validar_cpf(cpf):
    cpf = re.sub(r'\D', '', cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for i in range(9, 11):
        soma = sum(int(cpf[j]) * (i + 1 - j) for j in range(i))
        digito = (soma * 10 % 11) % 10
        if digito != int(cpf[i]):
            return False
    return True


class ClienteListView(LoginRequiredMixin, View):
    def get(self, request):
        q = request.GET.get('q', '')
        clientes = Cliente.objects.all()
        if q:
            clientes = clientes.filter(Q(nome__icontains=q) | Q(cpf__icontains=q) | Q(email__icontains=q))
        return render(request, 'clientes/lista.html', {'clientes': clientes, 'q': q})


class ClienteCreateView(LoginRequiredMixin, View):
    def get(self, request):
        return render(request, 'clientes/form.html', {'titulo': 'Novo Cliente'})

    def post(self, request):
        data = request.POST
        cpf_limpo = re.sub(r'\D', '', data.get('cpf', ''))
        if not validar_cpf(cpf_limpo):
            messages.error(request, 'CPF inválido.')
            return render(request, 'clientes/form.html', {'titulo': 'Novo Cliente', 'data': data})
        if Cliente.objects.filter(cpf=cpf_limpo).exists():
            messages.error(request, 'CPF já cadastrado.')
            return render(request, 'clientes/form.html', {'titulo': 'Novo Cliente', 'data': data})
        Cliente.objects.create(
            nome=data['nome'], cpf=cpf_limpo, email=data['email'],
            telefone=data['telefone'], endereco=data.get('endereco', '')
        )
        messages.success(request, 'Cliente cadastrado com sucesso!')
        return redirect('cliente_lista')


class ClienteEditView(LoginRequiredMixin, View):
    def get(self, request, pk):
        cliente = get_object_or_404(Cliente, pk=pk)
        return render(request, 'clientes/form.html', {'titulo': 'Editar Cliente', 'cliente': cliente})

    def post(self, request, pk):
        cliente = get_object_or_404(Cliente, pk=pk)
        data = request.POST
        cpf_limpo = re.sub(r'\D', '', data.get('cpf', ''))
        if not validar_cpf(cpf_limpo):
            messages.error(request, 'CPF inválido.')
            return render(request, 'clientes/form.html', {'titulo': 'Editar Cliente', 'cliente': cliente})
        if Cliente.objects.filter(cpf=cpf_limpo).exclude(pk=pk).exists():
            messages.error(request, 'CPF já cadastrado em outro cliente.')
            return render(request, 'clientes/form.html', {'titulo': 'Editar Cliente', 'cliente': cliente})
        cliente.nome = data['nome']
        cliente.cpf = cpf_limpo
        cliente.email = data['email']
        cliente.telefone = data['telefone']
        cliente.endereco = data.get('endereco', '')
        cliente.save()
        messages.success(request, 'Cliente atualizado com sucesso!')
        return redirect('cliente_lista')


class ClienteDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        cliente = get_object_or_404(Cliente, pk=pk)
        if not cliente.pode_ser_removido():
            messages.error(request, 'Cliente possui vendas registradas e não pode ser removido.')
        else:
            cliente.delete()
            messages.success(request, 'Cliente removido com sucesso!')
        return redirect('cliente_lista')
