from django.contrib.auth.models import AbstractUser
from django.db import models


class Usuario(AbstractUser):
    PERFIL_CHOICES = [
        ('ADMIN', 'Administrador'),
        ('FUNCIONARIO', 'Funcionário'),
    ]
    perfil = models.CharField(max_length=20, choices=PERFIL_CHOICES, default='FUNCIONARIO')

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'

    def __str__(self):
        return f'{self.username} ({self.get_perfil_display()})'

    def is_admin(self):
        return self.perfil == 'ADMIN'
