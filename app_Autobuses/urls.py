from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_autobuses, name='inicio_autobuses'),
    
    # Rutas para Ruta
    path('agregar-ruta/', views.agregar_ruta, name='agregar_ruta'),
    path('ver-rutas/', views.ver_rutas, name='ver_rutas'),
    path('actualizar-ruta/<int:ruta_id>/', views.actualizar_ruta, name='actualizar_ruta'),
    path('borrar-ruta/<int:ruta_id>/', views.borrar_ruta, name='borrar_ruta'),
]