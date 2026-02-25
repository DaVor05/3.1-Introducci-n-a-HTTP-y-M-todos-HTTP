from django.urls import path
from . import views

urlpatterns = [
    path('verduras/', views.inventario_verduras, name='inventario'),
]