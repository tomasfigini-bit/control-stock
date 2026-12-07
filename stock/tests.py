from datetime import date
from django.test import TestCase
from django.urls import reverse
from .models import Insumo, Movimiento
from .forms import MovimientoForm


class StockCalculoTests(TestCase):
    def setUp(self):
        self.tela = Insumo.objects.create(nombre="Tela algodón", unidad="metros", stock_minimo=5)

    def test_stock_inicial_es_cero(self):
        self.assertEqual(self.tela.stock_actual, 0)

    def test_stock_suma_ingresos_y_resta_egresos(self):
        Movimiento.objects.create(insumo=self.tela, tipo="ingreso", cantidad=20, fecha=date.today())
        Movimiento.objects.create(insumo=self.tela, tipo="egreso", cantidad=15, fecha=date.today())
        self.assertEqual(self.tela.stock_actual, 5)


class EgresoSinStockTests(TestCase):
    def setUp(self):
        self.tela = Insumo.objects.create(nombre="Tela algodón", unidad="metros", stock_minimo=5)
        Movimiento.objects.create(insumo=self.tela, tipo="ingreso", cantidad=20, fecha=date.today())

    def test_egreso_mayor_al_stock_es_rechazado(self):
        form = MovimientoForm(data={
            "insumo": self.tela.pk,
            "tipo": "egreso",
            "cantidad": 25,
            "fecha": date.today(),
            "motivo": "Prueba",
        })
        self.assertFalse(form.is_valid())

    def test_egreso_menor_al_stock_es_aceptado(self):
        form = MovimientoForm(data={
            "insumo": self.tela.pk,
            "tipo": "egreso",
            "cantidad": 15,
            "fecha": date.today(),
            "motivo": "Prueba",
        })
        self.assertTrue(form.is_valid())


class AlertasTests(TestCase):
    def setUp(self):
        self.tela = Insumo.objects.create(nombre="Tela algodón", unidad="metros", stock_minimo=10)

    def test_insumo_bajo_minimo_aparece_en_alertas(self):
        Movimiento.objects.create(insumo=self.tela, tipo="ingreso", cantidad=5, fecha=date.today())
        response = self.client.get(reverse("alertas"))
        self.assertContains(response, "Tela algodón")

    def test_insumo_sobre_minimo_no_aparece_en_alertas(self):
        Movimiento.objects.create(insumo=self.tela, tipo="ingreso", cantidad=20, fecha=date.today())
        response = self.client.get(reverse("alertas"))
        self.assertNotContains(response, "Tela algodón")


class ReporteTests(TestCase):
    def test_reporte_responde_ok(self):
        response = self.client.get(reverse("reporte"))
        self.assertEqual(response.status_code, 200)