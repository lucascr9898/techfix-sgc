from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProdutoListView.as_view(), name='produto_lista'),
    path('novo/', views.ProdutoCreateView.as_view(), name='produto_novo'),
    path('<int:pk>/editar/', views.ProdutoEditView.as_view(), name='produto_editar'),
    path('<int:pk>/excluir/', views.ProdutoDeleteView.as_view(), name='produto_excluir'),
]
