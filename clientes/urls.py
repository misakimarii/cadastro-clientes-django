from django.urls import path
from .views import cadastro_clientes

urlpatterns = [
    path('', cadastro_clientes, name='cadastro_clientes'),
]
