from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from datetime import datetime
from .models import Usuario, Articulo
from .forms import UsuarioModelForm, ArticuloModelForm, BusquedaAvanzadaArticuloForm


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


# ================= CRUD ARTÍCULOS =================

def articulo_lista(request):
    articulos = Articulo.objects.select_related('autor').all()
    return render(request, 'articulo/lista.html', {'articulos': articulos})


def articulo_create(request):
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = ArticuloModelForm(datosFormulario)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha creado el artículo '{formulario.cleaned_data.get('titulo')}' correctamente.")
                return redirect('articulo_lista')
            except Exception as e:
                messages.error(request, f"Error al guardar el artículo: {e}")

    return render(request, 'articulo/create.html', {'formulario': formulario})


def articulo_editar(request, articulo_id):
    articulo = get_object_or_404(Articulo, id=articulo_id)
    datosFormulario = request.POST if request.method == "POST" else None
    formulario = ArticuloModelForm(datosFormulario, instance=articulo)

    if request.method == "POST":
        if formulario.is_valid():
            try:
                formulario.save()
                messages.success(request, f"Se ha actualizado el artículo '{articulo.titulo}' correctamente.")
                return redirect('articulo_lista')
            except Exception as e:
                messages.error(request, f"Error al actualizar: {e}")

    return render(request, 'articulo/actualizar.html', {'formulario': formulario, 'articulo': articulo})


def articulo_eliminar(request, articulo_id):
    articulo = get_object_or_404(Articulo, id=articulo_id)
    if request.method == "POST":
        try:
            titulo = articulo.titulo
            articulo.delete()
            messages.success(request, f"Se ha eliminado el artículo '{titulo}' correctamente.")
        except Exception as e:
            messages.error(request, f"No se pudo eliminar: {e}")
    return redirect(request.META.get('HTTP_REFERER', 'articulo_lista'))


# ================= BÚSQUEDA AVANZADA =================

def articulo_buscar_avanzado(request):
    if len(request.GET) > 0:
        formulario = BusquedaAvanzadaArticuloForm(request.GET)
        if formulario.is_valid():
            mensaje_busqueda = "Se ha buscado por los siguientes valores:\n"
            QSarticulos = Articulo.objects.select_related("autor")

            textoBusqueda = formulario.cleaned_data.get('textoBusqueda')
            categorias = formulario.cleaned_data.get('categorias')
            autor = formulario.cleaned_data.get('autor')
            fechaDesde = formulario.cleaned_data.get('fecha_desde')
            fechaHasta = formulario.cleaned_data.get('fecha_hasta')

            if textoBusqueda != "":
                QSarticulos = QSarticulos.filter(Q(titulo__icontains=textoBusqueda) | Q(contenido__icontains=textoBusqueda))
                mensaje_busqueda += f"• Título o contenido que contengan '{textoBusqueda}'\n"

            if len(categorias) > 0:
                mensaje_busqueda += f"• Categoría sea {categorias[0]}"
                queryOR = Q(categoria=categorias[0])
                for cat in categorias[1:]:
                    mensaje_busqueda += f" o {cat}"
                    queryOR |= Q(categoria=cat)
                mensaje_busqueda += "\n"
                QSarticulos = QSarticulos.filter(queryOR)

            if autor is not None:
                QSarticulos = QSarticulos.filter(autor=autor)
                mensaje_busqueda += f"• Autor: {autor.nombre} {autor.apellidos}\n"

            if fechaDesde is not None:
                mensaje_busqueda += f"• Fecha mayor o igual a {datetime.strftime(fechaDesde, '%d-%m-%Y')}\n"
                QSarticulos = QSarticulos.filter(fecha_publicacion__gte=fechaDesde)

            if fechaHasta is not None:
                mensaje_busqueda += f"• Fecha menor o igual a {datetime.strftime(fechaHasta, '%d-%m-%Y')}\n"
                QSarticulos = QSarticulos.filter(fecha_publicacion__lte=fechaHasta)

            articulos = QSarticulos.all()
            return render(request, 'articulo/lista_busqueda.html', {
                "articulos_mostrar": articulos,
                "texto_busqueda": mensaje_busqueda
            })
    else:
        formulario = BusquedaAvanzadaArticuloForm(None)

    return render(request, 'articulo/busqueda_avanzada.html', {"formulario": formulario})


# ================= APARTADO DE ELIMINACIÓN =================

def panel_eliminacion(request):
    usuarios = Usuario.objects.all()
    articulos = Articulo.objects.select_related('autor').all()
    return render(request, 'panel_eliminacion.html', {
        'usuarios': usuarios,
        'articulos': articulos
    })
