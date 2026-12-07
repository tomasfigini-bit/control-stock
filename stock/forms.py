from django import forms
from .models import Movimiento


class MovimientoForm(forms.ModelForm):
    class Meta:
        model = Movimiento
        fields = ["insumo", "tipo", "cantidad", "fecha", "motivo"]
        widgets = {"fecha": forms.DateInput(attrs={"type": "date"})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for campo in self.fields.values():
            campo.widget.attrs["class"] = "form-control"

    def clean(self):
        cleaned = super().clean()
        insumo = cleaned.get("insumo")
        tipo = cleaned.get("tipo")
        cantidad = cleaned.get("cantidad")

        if insumo and tipo == "egreso" and cantidad:
            disponible = insumo.stock_actual
            # Si se está editando un egreso del mismo insumo, se devuelve su cantidad
            if self.instance.pk and self.instance.insumo_id == insumo.pk and self.instance.tipo == "egreso":
                disponible += self.instance.cantidad
            if cantidad > disponible:
                raise forms.ValidationError(
                    f"Stock insuficiente. Disponible: {disponible} {insumo.unidad}."
                )
        return cleaned