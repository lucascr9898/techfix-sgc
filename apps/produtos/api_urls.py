from django.urls import path
from .api_views import ProdutoListCreateAPI, ProdutoDetailAPI

urlpatterns = [
    path('', ProdutoListCreateAPI.as_view(), name='api_produto_list'),
    path('<int:pk>/', ProdutoDetailAPI.as_view(), name='api_produto_detail'),
]
