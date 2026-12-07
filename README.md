# Control de stock

Sistema web para controlar el stock de telas e insumos de una blanquería con taller de confección. Registra ingresos y egresos, calcula el stock disponible, avisa cuando un material está por debajo del mínimo y emite reportes por período.

Trabajo final de la Tecnicatura en Programación de Computadoras (Universidad de Belgrano).

## Funcionalidades

- **Insumos:** alta, baja y modificación desde el panel de administración, con unidad de medida y stock mínimo.
- **Movimientos:** registro de ingresos y egresos. Un egreso no puede superar el stock disponible.
- **Alertas:** listado de insumos cuyo stock actual está por debajo del mínimo.
- **Reporte:** stock actual de cada insumo y movimientos filtrados por fecha.

## Tecnologías

- Python 3.11 o superior
- Django
- SQLite (base de datos incluida en Django)
- Bootstrap 5 (interfaz)

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone https://github.com/tomasfigini-bit/control-stock.git
   cd control-stock
   ```

2. Crear y activar el entorno virtual:

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

4. Aplicar las migraciones:

   ```bash
   python manage.py migrate
   ```

5. Crear un usuario administrador:

   ```bash
   python manage.py createsuperuser
   ```

6. Iniciar el servidor:

   ```bash
   python manage.py runserver
   ```

## Uso

- **Movimientos:** http://127.0.0.1:8000/movimientos/ muestra el historial. El botón "Nuevo movimiento" registra un ingreso o egreso.
- **Alertas:** http://127.0.0.1:8000/alertas/ lista los insumos por debajo del stock mínimo.
- **Reporte:** http://127.0.0.1:8000/reporte/ muestra el stock actual y permite filtrar movimientos por fecha.
- **Admin:** http://127.0.0.1:8000/admin/ permite cargar insumos y administrar datos.

## Estructura del proyecto

```text
control-stock/
├── config/              # Configuración de Django (settings, urls)
├── stock/               # Aplicación principal
│   ├── models.py        # Insumo y Movimiento
│   ├── forms.py         # Formulario de movimientos con control de stock
│   ├── views.py         # Vistas: movimientos, alertas y reporte
│   ├── urls.py          # Rutas de la aplicación
│   ├── admin.py         # Registro de modelos en el admin
│   ├── tests.py         # Pruebas automáticas
│   └── templates/stock/ # Plantillas HTML
├── docs/                # Propuesta de trabajo e imágenes
├── manage.py
└── requirements.txt
```

## Pruebas

```bash
python manage.py test stock
```

## Licencia

Distribuido bajo licencia MIT.