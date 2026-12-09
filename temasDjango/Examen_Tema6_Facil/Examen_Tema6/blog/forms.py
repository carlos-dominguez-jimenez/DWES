from django import forms
from django.forms import ModelForm
# [CAMBIAR EN EL EXAMEN]: Cambia 'Producto' por el nombre de tu segundo modelo si lo renombraste
from .models import Usuario, Producto


# ==============================================================================
# FORMULARIO MODELO 1 (USUARIO)
# Usa fields = '__all__' para que cualquier campo nuevo de models.py salga solo.
# ==============================================================================
class UsuarioModelForm(ModelForm):
    class Meta:
        model = Usuario
        fields = '__all__'
        widgets = {
            # [CAMBIAR EN EL EXAMEN]: Si añades otro campo DateField, ponlo aquí para que salga el selector de fecha
            "fecha_alta": forms.SelectDateWidget(years=range(2000, 2030)),
        }

    def clean(self):
        super().clean()
        usuario_id = self.cleaned_data.get('id')
        nombre = self.cleaned_data.get('nombre')

        # Validación de ID único (permite editar el mismo registro sin dar error de duplicado)
        if usuario_id is not None:
            existe = Usuario.objects.filter(id=usuario_id).first()
            if existe and (not self.instance or existe.pk != self.instance.pk):
                self.add_error('id', 'Ya existe un usuario con este ID.')

        if nombre and len(nombre) < 2:
            self.add_error('nombre', 'El nombre debe tener al menos 2 caracteres.')

        return self.cleaned_data


# ==============================================================================
# [CAMBIAR EN EL EXAMEN - PASO 3]: FORMULARIO MODELO 2 (ACTUALMENTE: ProductoModelForm)
# 1. Cambia 'model = Producto' por tu nuevo modelo.
# 2. Ajusta el ChoiceField si cambiaste el nombre del campo de opciones (ej: 'categoria').
# 3. Modifica las validaciones dentro de clean() según las reglas del examen.
# ==============================================================================
class ProductoModelForm(ModelForm):
    # Campo desplegable (ChoiceField)
    categoria = forms.ChoiceField(
        label="Categoría",
        choices=Producto.OPCIONES,
        widget=forms.Select()
    )

    class Meta:
        model = Producto
        fields = '__all__'  # <-- Carga TODOS los atributos automáticamente sin tener que escribirlos
        widgets = {
            # [CAMBIAR EN EL EXAMEN]: Pon aquí los campos tipo DateField de tu modelo
            "fecha_registro": forms.SelectDateWidget(years=range(2000, 2030)),
        }

    def clean(self):
        super().clean()
        # [CAMBIAR EN EL EXAMEN]: Obtén aquí los atributos que quieras validar
        nombre = self.cleaned_data.get('nombre')
        descripcion = self.cleaned_data.get('descripcion')
        precio = self.cleaned_data.get('precio')

        # Ejemplo 1: Validar que no se repita el nombre
        if nombre:
            existe = Producto.objects.filter(nombre=nombre).first()
            if existe and (not self.instance or existe.pk != self.instance.pk):
                self.add_error('nombre', 'Ya existe un registro con este nombre.')

        # Ejemplo 2: Validar mínimo 20 palabras en un TextField
        if descripcion:
            palabras = descripcion.split()
            if len(palabras) < 20:
                self.add_error('descripcion', f'Mínimo 20 palabras (llevas {len(palabras)}).')

        # Ejemplo 3: Validar rango numérico (ej: entre 1 y 5000)
        if precio is not None and (precio < 1 or precio > 5000):
            self.add_error('precio', 'El valor debe estar entre 1 y 5000.')

        return self.cleaned_data


# ==============================================================================
# [CAMBIAR EN EL EXAMEN - PASO 4]: FORMULARIO DE BÚSQUEDA AVANZADA
# Ajusta los filtros que te pida el examen (texto, choices, relación, fechas...)
# ==============================================================================
class BusquedaAvanzadaForm(forms.Form):
    texto = forms.CharField(label="Texto (Nombre o Descripción)", required=False)
    categorias = forms.MultipleChoiceField(
        label="Categorías",
        choices=Producto.OPCIONES,  # <-- Cambiar si cambias el modelo
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    usuario = forms.ModelChoiceField(
        label="Filtrar por Usuario",
        queryset=Usuario.objects.all(),
        required=False,
        empty_label="Todos los usuarios"
    )
    precio_max = forms.DecimalField(label="Precio máximo", required=False)
    fecha_desde = forms.DateField(label="Fecha desde", required=False, widget=forms.SelectDateWidget(years=range(2000, 2030)))
    fecha_hasta = forms.DateField(label="Fecha hasta", required=False, widget=forms.SelectDateWidget(years=range(2000, 2030)))

    def clean(self):
        super().clean()
        texto = self.cleaned_data.get('texto')
        categorias = self.cleaned_data.get('categorias')
        usuario = self.cleaned_data.get('usuario')
        precio_max = self.cleaned_data.get('precio_max')
        f_desde = self.cleaned_data.get('fecha_desde')
        f_hasta = self.cleaned_data.get('fecha_hasta')

        # Obligar a rellenar al menos un campo
        if not texto and not categorias and not usuario and precio_max is None and not f_desde and not f_hasta:
            self.add_error('texto', 'Debes rellenar al menos un campo para buscar.')

        if texto and len(texto) < 3:
            self.add_error('texto', 'Introduce al menos 3 caracteres para buscar por texto.')

        if f_desde and f_hasta and f_hasta < f_desde:
            self.add_error('fecha_hasta', 'La fecha hasta no puede ser menor que la fecha desde.')

        return self.cleaned_data
