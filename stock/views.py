from datetime import date

from django.shortcuts import render, redirect
from .models import Insumo, Movimiento
from .forms import MovimientoForm


def movimiento_nuevo(request):
    """Muestra el formulario para registrar un movimiento y lo guarda al enviarlo.

    Si la validación falla (por ejemplo, un egreso sin stock suficiente),
    vuelve a mostrar el formulario con el mensaje de error.
    """
    if request.method == "POST":
        form = MovimientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("movimientos")
    else:
        form = MovimientoForm()
    return render(request, "stock/movimiento_form.html", {"form": form})


def movimientos(request):
    """Lista todos los movimientos, del más reciente al más antiguo."""
    lista = Movimiento.objects.select_related("insumo").order_by("-fecha", "-id")
    return render(request, "stock/movimientos.html", {"movimientos": lista})


def alertas(request):
    """Lista los insumos cuyo stock actual está por debajo del mínimo definido."""
    insumos = [i for i in Insumo.objects.all() if i.stock_actual < i.stock_minimo]
    return render(request, "stock/alertas.html", {"insumos": insumos})


def reporte(request):
    """Muestra el stock actual de cada insumo y los movimientos de un período.

    El período se toma de los parámetros ?desde= y ?hasta= de la URL.
    Si no se indican, se muestran todos los movimientos.
    """
    desde = request.GET.get("desde")
    hasta = request.GET.get("hasta")

    insumos = Insumo.objects.all()
    movs = Movimiento.objects.select_related("insumo").order_by("fecha", "id")

    if desde:
        movs = movs.filter(fecha__gte=desde)
    if hasta:
        movs = movs.filter(fecha__lte=hasta)

    resumen = [
        {"insumo": i, "stock": i.stock_actual}
        for i in insumos
    ]
    return render(request, "stock/reporte.html", {
        "resumen": resumen,
        "movimientos": movs,
        "desde": desde or "",
        "hasta": hasta or "",
    })