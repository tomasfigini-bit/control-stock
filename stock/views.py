from django.shortcuts import render, redirect
from .models import Insumo, Movimiento
from .forms import MovimientoForm


def movimiento_nuevo(request):
    if request.method == "POST":
        form = MovimientoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("movimientos")
    else:
        form = MovimientoForm()
    return render(request, "stock/movimiento_form.html", {"form": form})


def movimientos(request):
    lista = Movimiento.objects.select_related("insumo").order_by("-fecha", "-id")
    return render(request, "stock/movimientos.html", {"movimientos": lista})


def alertas(request):
    insumos = [i for i in Insumo.objects.all() if i.stock_actual < i.stock_minimo]
    return render(request, "stock/alertas.html", {"insumos": insumos})