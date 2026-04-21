from django.urls import path
from .api_views import ClienteListCreateAPI, ClienteDetailAPI

urlpatterns = [
    path('', ClienteListCreateAPI.as_view(), name='api_cliente_list'),
    path('<int:pk>/', ClienteDetailAPI.as_view(), name='api_cliente_detail'),
]
