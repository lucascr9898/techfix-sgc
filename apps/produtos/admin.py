from django.contrib import admin
from .models import Produto
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "preco", "quantidade_estoque"]
    list_filter = ["categoria"]
    search_fields = ["nome"]
