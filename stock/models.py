from django.db import models


class Insumo(models.Model):
    """Material que se controla en el stock: tela, hilo, avío, bolsa, etc.

    El stock no se guarda como un número fijo: se calcula siempre a partir
    de los movimientos registrados, sumando ingresos y restando egresos.
    """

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
        """Devuelve el stock disponible: total de ingresos menos total de egresos.

        Si no hay movimientos, el stock es 0.
        """
        ingresos = self.movimientos.filter(tipo="ingreso").aggregate(
            total=models.Sum("cantidad"))["total"] or 0
        egresos = self.movimientos.filter(tipo="egreso").aggregate(
            total=models.Sum("cantidad"))["total"] or 0
        return ingresos - egresos


class Movimiento(models.Model):
    """Registro de un ingreso o egreso de un insumo en una fecha determinada.

    Cada movimiento queda guardado como historial, por lo que cualquier
    diferencia de stock puede rastrearse hasta el movimiento que la originó.
    """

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