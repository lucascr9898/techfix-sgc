from django.urls import path
from . import views

urlpatterns = [
    path('', views.ClienteListView.as_view(), name='cliente_lista'),
    path('novo/', views.ClienteCreateView.as_view(), name='cliente_novo'),
    path('<int:pk>/editar/', views.ClienteEditView.as_view(), name='cliente_editar'),
    path('<int:pk>/excluir/', views.ClienteDeleteView.as_view(), name='cliente_excluir'),
]
