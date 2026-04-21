from django.db import models


class Produto(models.Model):
    CATEGORIA_CHOICES = [
        ('HARDWARE', 'Hardware'),
        ('SOFTWARE', 'Software'),
        ('SERVICO', 'Serviço'),
        ('ACESSORIO', 'Acessório'),
        ('OUTRO', 'Outro'),
    ]
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade_estoque = models.IntegerField(default=0)
    estoque_minimo = models.IntegerField(default=5)
    categoria = models.CharField(max_length=20, choices=CATEGORIA_CHOICES, default='OUTRO')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['nome']

    def __str__(self):
        return self.nome

    def estoque_baixo(self):
        return self.quantidade_estoque <= self.estoque_minimo

    def disponivel(self, quantidade=1):
        return self.quantidade_estoque >= quantidade
