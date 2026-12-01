from django.urls import path
from . import views

urlpatterns = [
    path('', views.paginaExterna, name='externa'),
]
