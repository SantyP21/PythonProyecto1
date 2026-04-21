from django.shortcuts import render, redirect
from .models import Producto
from .forms import ClienteForm, ProductoForm, PedidoForm

def home(request):
    return render(request, "tienda/home.html")

def crear_cliente(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tienda:home")
    else:
        form = ClienteForm()

    return render(request, "tienda/cliente.html", {"form": form})

def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tienda:home")
    else:
        form = ProductoForm()

    return render(request, "tienda/producto.html", {"form": form})

def crear_pedido(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("tienda:home")
    else:
        form = PedidoForm()

    return render(request, "tienda/pedido.html", {"form": form})

def buscar_producto(request):
    busqueda = request.GET.get("busqueda", "")

    productos = []
    if busqueda:
        productos = Producto.objects.filter(nombre__icontains=busqueda)

    return render(
        request,
        "tienda/buscador.html",
        {"busqueda": busqueda, "productos": productos},
    )
# Create your views here.
