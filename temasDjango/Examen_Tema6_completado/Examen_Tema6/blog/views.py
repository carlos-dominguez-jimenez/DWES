# blog/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from datetime import datetime
from .models import Usuario, Producto
from .forms import UsuarioModelForm, ProductoModelForm, BusquedaAvanzadaProductoForm


def index(request):
    return render(request, 'index.html')


# ================= CRUD USUARIOS =================

def usuario_lista(request):
    usuarios = Usuario.objects.all()
    return render(request, 'usuario/lista.html', {'usuarios': usuarios})


def usuario_create(request):
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = UsuarioModelForm(datosFormulario)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha creado el usuario {formulario.cleaned_data.get('nombre')} correctamente.")
                return redirect('usuario_lista')
            except Exception as e:
                messages.error(request, f"Error al guardar el usuario: {e}")

    return render(request, 'usuario/create.html', {'formulario': formulario})


def usuario_editar(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = UsuarioModelForm(datosFormulario, instance=usuario)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha actualizado el usuario {usuario.nombre} correctamente.")
                return redirect('usuario_lista')
            except Exception as e:
                messages.error(request, f"Error al actualizar: {e}")

    return render(request, 'usuario/actualizar.html', {'formulario': formulario, 'usuario': usuario})


def usuario_eliminar(request, usuario_id):
    usuario = get_object_or_404(Usuario, id=usuario_id)
    if request.method == "POST":
        try:
            nombre = usuario.nombre
            usuario.delete()
            messages.success(request, f"Se ha eliminado el usuario {nombre} correctamente.")
        except Exception as e:
            messages.error(request, f"No se pudo eliminar: {e}")
    return redirect(request.META.get('HTTP_REFERER', 'usuario_lista'))


# ================= CRUD PRODUCTOS =================

def producto_lista(request):
    productos = Producto.objects.select_related('usuario').all()
    return render(request, 'producto/lista.html', {'productos': productos})


def producto_create(request):
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = ProductoModelForm(datosFormulario)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha creado el producto '{formulario.cleaned_data.get('nombre')}' correctamente.")
                return redirect('producto_lista')
            except Exception as e:
                messages.error(request, f"Error al guardar el producto: {e}")

    return render(request, 'producto/create.html', {'formulario': formulario})


def producto_editar(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = ProductoModelForm(datosFormulario, instance=producto)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha actualizado el producto '{producto.nombre}' correctamente.")
                return redirect('producto_lista')
            except Exception as e:
                messages.error(request, f"Error al actualizar: {e}")

    return render(request, 'producto/actualizar.html', {'formulario': formulario, 'producto': producto})


def producto_eliminar(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == "POST":
        try:
            nombre = producto.nombre
            producto.delete()
            messages.success(request, f"Se ha eliminado el producto '{nombre}' correctamente.")
        except Exception as e:
            messages.error(request, f"No se pudo eliminar: {e}")
    return redirect(request.META.get('HTTP_REFERER', 'producto_lista'))


# ================= BÚSQUEDA AVANZADA =================

def producto_buscar_avanzado(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaProductoForm(request.GET)
        if formulario.is_valid():
            mensaje_busqueda = "Se ha buscado por los siguientes valores:\n"
            QSproductos = Producto.objects.select_related("usuario")

            textoBusqueda = formulario.cleaned_data.get('textoBusqueda')
            categorias = formulario.cleaned_data.get('categorias')
            usuario = formulario.cleaned_data.get('usuario')
            precio_max = formulario.cleaned_data.get('precio_max')
            fechaDesde = formulario.cleaned_data.get('fecha_desde')
            fechaHasta = formulario.cleaned_data.get('fecha_hasta')

            if textoBusqueda != "":
                QSproductos = QSproductos.filter(Q(nombre__icontains=textoBusqueda) | Q(descripcion__icontains=textoBusqueda))
                mensaje_busqueda += f"• Nombre o descripción que contengan '{textoBusqueda}'\n"

            if len(categorias) > 0:
                mensaje_busqueda += f"• Categoría sea {categorias[0]}"
                queryOR = Q(categoria=categorias[0])
                for cat in categorias[1:]:
                    mensaje_busqueda += f" o {cat}"
                    queryOR |= Q(categoria=cat)
                mensaje_busqueda += "\n"
                QSproductos = QSproductos.filter(queryOR)

            if usuario is not None:
                QSproductos = QSproductos.filter(usuario=usuario)
                mensaje_busqueda += f"• Usuario: {usuario.nombre} {usuario.apellidos}\n"

            if precio_max is not None:
                QSproductos = QSproductos.filter(precio__lte=precio_max)
                mensaje_busqueda += f"• Precio menor o igual a {precio_max} €\n"

            if fechaDesde is not None:
                mensaje_busqueda += f"• Fecha mayor o igual a {datetime.strftime(fechaDesde, '%d-%m-%Y')}\n"
                QSproductos = QSproductos.filter(fecha_registro__gte=fechaDesde)

            if fechaHasta is not None:
                mensaje_busqueda += f"• Fecha menor o igual a {datetime.strftime(fechaHasta, '%d-%m-%Y')}\n"
                QSproductos = QSproductos.filter(fecha_registro__lte=fechaHasta)

            productos = QSproductos.all()
            return render(request, 'producto/lista_busqueda.html', {
                "productos_mostrar": productos,
                "texto_busqueda": mensaje_busqueda
            })
    else:
        formulario = BusquedaAvanzadaProductoForm(None)

    return render(request, 'producto/busqueda_avanzada.html', {"formulario": formulario})


# ================= APARTADO DE ELIMINACIÓN =================

def panel_eliminacion(request):
    usuarios = Usuario.objects.all()
    productos = Producto.objects.select_related('usuario').all()
    return render(request, 'panel_eliminacion.html', {
        'usuarios': usuarios,
        'productos': productos
    })