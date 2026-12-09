
from django.db import models
from django.db.models import Sum
from decimal import Decimal


class MetaAhorro(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    cantidad_objetivo = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_creacion = models.DateField(auto_now_add=True)
    completada = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

    @property
    def total_ahorrado(self):
        total = self.movimientos.aggregate(
            total=Sum('cantidad')
        )['total']

        return total or Decimal('0.00')

    @property
    def faltante(self):
        return max(
            self.cantidad_objetivo - self.total_ahorrado,
            Decimal('0.00')
        )

    @property
    def porcentaje(self):
        if self.cantidad_objetivo <= 0:
            return Decimal('0.00')

        porcentaje = (
            self.total_ahorrado / self.cantidad_objetivo
        ) * Decimal('100')

        return min(porcentaje, Decimal('100.00'))

    def actualizar_estado(self):
        nuevo_estado = self.total_ahorrado >= self.cantidad_objetivo

        if self.completada != nuevo_estado:
            self.completada = nuevo_estado
            self.save(update_fields=['completada'])

    def registrar_deposito(self, cantidad):
        movimiento = Movimiento.objects.create(
            meta=self,
            cantidad=cantidad
        )

        self.actualizar_estado()

        return movimiento


class Movimiento(models.Model):
    meta = models.ForeignKey(
        MetaAhorro,
        on_delete=models.CASCADE,
        related_name='movimientos'
    )
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.meta.nombre} - {self.cantidad}"
