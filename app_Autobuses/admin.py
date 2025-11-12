from django.contrib import admin
from .models import Ruta

@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ['clave_ruta', 'nombre_ruta', 'terminal_origen', 'terminal_destino', 'precio_base', 'disponible']
    list_filter = ['disponible']
    search_fields = ['clave_ruta', 'nombre_ruta', 'terminal_origen']
    list_per_page = 10