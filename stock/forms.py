from django import forms
from .models import Movimiento


class MovimientoForm(forms.ModelForm):
    """Formulario para registrar un movimiento de stock.

    Además de validar los campos habituales, controla que un egreso
    no supere el stock disponible del insumo.
    """

    class Meta:
        model = Movimiento
        fields = ["insumo", "tipo", "cantidad", "fecha", "motivo"]
        widgets = {"fecha": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        """Aplica la clase de Bootstrap a todos los campos del formulario."""
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"

    def clean(self):
        """Rechaza un egreso si su cantidad supera el stock disponible.

        Al editar un egreso existente del mismo insumo, se suma de nuevo
        su cantidad original, porque ese valor ya estaba descontado.
        """
        cleaned = super().clean()
        insumo = cleaned.get("insumo")
        tipo = cleaned.get("tipo")
        cantidad = cleaned.get("cantidad")

        if insumo and tipo == "egreso" and cantidad:
            disponible = insumo.stock_actual
            if self.instance.pk and self.instance.insumo_id == insumo.pk and self.instance.tipo == "egreso":
                disponible += self.instance.cantidad
            if cantidad > disponible:
                raise forms.ValidationError(
                    f"Stock insuficiente. Disponible: {disponible} {insumo.unidad}."
                )
        return cleaned