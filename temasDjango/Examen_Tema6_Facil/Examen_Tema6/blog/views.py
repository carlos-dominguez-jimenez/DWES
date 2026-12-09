from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
# [CAMBIAR EN EL EXAMEN]: Si cambias 'Producto' por otro modelo, actualiza estos dos imports
from .models import Usuario, Producto
from .forms import UsuarioModelForm, ProductoModelForm, BusquedaAvanzadaForm


def index(request):
    return render(request, 'index.html')


# ================= CRUD MODELO 1: USUARIO =================

def usuario_lista(request):
    return render(request, 'usuario_lista.html', {'lista': Usuario.objects.all()})


# Esta única vista sirve tanto para CREAR (pk=None) como para EDITAR (pk con valor)
def usuario_form(request, pk=None):
    instancia = get_object_or_404(Usuario, pk=pk) if pk else None
    form = UsuarioModelForm(request.POST or None, instance=instancia)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Usuario guardado correctamente.")
        return redirect('usuario_lista')

    return render(request, 'formulario.html', {
        'form': form,
        'titulo': 'Usuario',
        'volver': 'usuario_lista'
    })


def usuario_eliminar(request, pk):
    obj = get_object_or_404(Usuario, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, "Usuario eliminado correctamente.")
    return redirect(request.META.get('HTTP_REFERER', 'usuario_lista'))


# ================= CRUD MODELO 2: PRODUCTO =================

def item_lista(request):
    # [CAMBIAR EN EL EXAMEN]: Cambia 'Producto' por tu modelo y 'usuario' por el nombre de tu ForeignKey (o quita select_related)
    lista = Producto.objects.select_related('usuario').all()
    return render(request, 'item_lista.html', {'lista': lista})


def item_form(request, pk=None):
    # [CAMBIAR EN EL EXAMEN]: Cambia 'Producto', 'ProductoModelForm' y el texto de 'titulo'
    instancia = get_object_or_404(Producto, pk=pk) if pk else None
    form = ProductoModelForm(request.POST or None, instance=instancia)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Registro guardado correctamente.")
        return redirect('item_lista')

    return render(request, 'formulario.html', {
        'form': form,
        'titulo': 'Producto',  # <-- Cambia este título si cambias el modelo
        'volver': 'item_lista'
    })


def item_eliminar(request, pk):
    # [CAMBIAR EN EL EXAMEN]: Cambia 'Producto' por tu modelo
    obj = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, "Registro eliminado correctamente.")
    return redirect(request.META.get('HTTP_REFERER', 'item_lista'))


# ================= BÚSQUEDA AVANZADA =================

def busqueda_avanzada(request):
    resultados = None
    if len(request.GET) > 0:
        form = BusquedaAvanzadaForm(request.GET)
        if form.is_valid():
            # [CAMBIAR EN EL EXAMEN - PASO 5]: Cambia 'Producto' y adapta los filtros .filter() a tus nuevos campos
            qs = Producto.objects.select_related('usuario').all()

            texto = form.cleaned_data.get('texto')
            cats = form.cleaned_data.get('categorias')
            usr = form.cleaned_data.get('usuario')
            precio_max = form.cleaned_data.get('precio_max')
            f_desde = form.cleaned_data.get('fecha_desde')
            f_hasta = form.cleaned_data.get('fecha_hasta')

            if texto:
                # Cambia 'nombre' y 'descripcion' por los campos de texto de tu modelo
                qs = qs.filter(Q(nombre__icontains=texto) | Q(descripcion__icontains=texto))

            if cats:
                q_or = Q(categoria=cats[0])
                for c in cats[1:]:
                    q_or |= Q(categoria=c)
                qs = qs.filter(q_or)

            if usr:
                qs = qs.filter(usuario=usr)

            if precio_max is not None:
                qs = qs.filter(precio__lte=precio_max)

            if f_desde:
                qs = qs.filter(fecha_registro__gte=f_desde)

            if f_hasta:
                qs = qs.filter(fecha_registro__lte=f_hasta)

            resultados = qs
    else:
        form = BusquedaAvanzadaForm()

    return render(request, 'busqueda.html', {'form': form, 'resultados': resultados})


# ================= APARTADO DE ELIMINACIÓN =================

def panel_eliminacion(request):
    # [CAMBIAR EN EL EXAMEN]: Cambia 'Producto' por tu segundo modelo
    return render(request, 'panel_eliminacion.html', {
        'usuarios': Usuario.objects.all(),
        'items': Producto.objects.all(),
    })
