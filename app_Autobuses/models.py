from django.db import models

class Ruta(models.Model):
    clave_ruta = models.CharField(max_length=10, unique=True, verbose_name="Clave de Ruta")
    nombre_ruta = models.CharField(max_length=100, verbose_name="Nombre de Ruta")
    terminal_origen = models.CharField(max_length=100, verbose_name="Terminal Origen")
    terminal_destino = models.CharField(max_length=100, verbose_name="Terminal Destino")
    distancia_km = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Distancia (km)")
    duracion_estimada_min = models.IntegerField(verbose_name="Duración Estimada (min)")
    precio_base = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio Base")
    disponible = models.BooleanField(default=True, verbose_name="Disponible")
    
    def __str__(self):
        return f"{self.clave_ruta} - {self.terminal_origen} a {self.terminal_destino}"
    
    class Meta:
        verbose_name = "Ruta"
        verbose_name_plural = "Rutas"