from django.db import models


class Insumo(models.Model):
    UNIDADES = [
        ("metros", "Metros"),
        ("unidades", "Unidades"),
        ("kilos", "Kilos"),
    ]

    nombre = models.CharField(max_length=100)
    unidad = models.CharField(max_length=20, choices=UNIDADES)
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.nombre

    @property
    def stock_actual(self):
        ingresos = self.movimientos.filter(tipo="ingreso").aggregate(
            total=models.Sum("cantidad"))["total"] or 0
        egresos = self.movimientos.filter(tipo="egreso").aggregate(
            total=models.Sum("cantidad"))["total"] or 0
        return ingresos - egresos


class Movimiento(models.Model):
    TIPOS = [
        ("ingreso", "Ingreso"),
        ("egreso", "Egreso"),
    ]

    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name="movimientos")
    tipo = models.CharField(max_length=10, choices=TIPOS)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateField()
    motivo = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return f"{self.tipo} de {self.cantidad} {self.insumo.nombre}"