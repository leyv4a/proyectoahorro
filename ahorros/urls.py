from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('metas/', views.metas, name='metas'),
    path('metas/crear/', views.crear_meta, name='crear_meta'),
    path('movimientos/', views.movimientos, name='movimientos'),
    path('movimientos/crear/', views.crear_movimiento, name='crear_movimiento'),
]