from django.urls import path
from .import views

app_name = "tienda"

urlpatterns = [
    path("", views.home, name="home"),
    path("clientes/crear/", views.crear_cliente, name="crear_cliente"),
    path("productos/crear/", views.crear_producto, name="crear_producto"),
    path("pedidos/crear/", views.crear_pedido, name="crear_pedido"),
    path("productos/buscar/", views.buscar_producto, name="buscar_producto"),
]