#!/usr/bin/env python3
"""
TechFix SGC — Script de configuração inicial
Execute: python setup.py
"""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'techfix.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.core.management import call_command
from apps.usuarios.models import Usuario

print("=" * 50)
print("  TechFix SGC — Configuração Inicial")
print("=" * 50)

print("\n[1/3] Criando tabelas do banco de dados...")
call_command('makemigrations', '--no-input')
call_command('migrate', '--no-input')
print("      ✓ Banco de dados configurado!")

print("\n[2/3] Criando usuário administrador...")
if not Usuario.objects.filter(username='admin').exists():
    Usuario.objects.create_superuser(
        username='admin',
        password='admin123',
        email='admin@techfix.com',
        perfil='ADMIN',
        first_name='Administrador'
    )
    print("      ✓ Admin criado! Login: admin / Senha: admin123")
else:
    print("      ✓ Admin já existe.")

print("\n[3/3] Criando usuário funcionário de exemplo...")
if not Usuario.objects.filter(username='funcionario').exists():
    Usuario.objects.create_user(
        username='funcionario',
        password='func123',
        email='func@techfix.com',
        perfil='FUNCIONARIO',
        first_name='Funcionário'
    )
    print("      ✓ Funcionário criado! Login: funcionario / Senha: func123")
else:
    print("      ✓ Funcionário já existe.")

print("\n" + "=" * 50)
print("  ✅ Configuração concluída!")
print("=" * 50)
print("\nPara iniciar o servidor:")
print("  python manage.py runserver")
print("\nAcesse: http://127.0.0.1:8000/")
print("Admin Django: http://127.0.0.1:8000/admin/")
print("=" * 50)
