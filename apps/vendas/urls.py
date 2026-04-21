from django.urls import path
from . import views

urlpatterns = [
    path('', views.VendaListView.as_view(), name='venda_lista'),
    path('nova/', views.VendaCreateView.as_view(), name='venda_nova'),
    path('<int:pk>/', views.VendaDetailView.as_view(), name='venda_detalhe'),
]
