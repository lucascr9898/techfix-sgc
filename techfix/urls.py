from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from apps.usuarios.views import LoginView, LogoutView, DashboardView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', DashboardView.as_view(), name='dashboard'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('clientes/', include('apps.clientes.urls')),
    path('produtos/', include('apps.produtos.urls')),
    path('vendas/', include('apps.vendas.urls')),
    path('relatorios/', include('apps.relatorios.urls')),
    # API REST
    path('api/', include([
        path('auth/', include('apps.usuarios.api_urls')),
        path('clientes/', include('apps.clientes.api_urls')),
        path('produtos/', include('apps.produtos.api_urls')),
        path('vendas/', include('apps.vendas.api_urls')),
        path('relatorios/', include('apps.relatorios.api_urls')),
    ])),
]
