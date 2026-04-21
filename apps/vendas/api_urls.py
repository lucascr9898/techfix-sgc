from django.urls import path
from .api_views import VendaListAPI, VendaDetailAPI, VendaCreateAPI

urlpatterns = [
    path('', VendaListAPI.as_view(), name='api_venda_list'),
    path('criar/', VendaCreateAPI.as_view(), name='api_venda_criar'),
    path('<int:pk>/', VendaDetailAPI.as_view(), name='api_venda_detail'),
]
