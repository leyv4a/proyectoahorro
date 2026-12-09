from django.db import models


class MetaAhorro(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    cantidad_objetivo = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_creacion = models.DateField(auto_now_add=True)
    completada = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre


class Movimiento(models.Model):
    meta = models.ForeignKey(MetaAhorro, on_delete=models.CASCADE, related_name='movimientos')
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.meta.nombre} - {self.cantidad}"
