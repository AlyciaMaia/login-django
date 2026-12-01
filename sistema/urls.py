"""URLs principais do projeto: delega tudo para o app 'cadastro'."""
from django.urls import path, include

urlpatterns = [
    path('', include('cadastro.urls')),
]
