from django import forms
from django.forms import ModelForm
from .models import Usuario, Producto


class UsuarioModelForm(ModelForm):
    class Meta:
        model = Usuario
        fields = ['id', 'nombre', 'apellidos', 'fecha_alta']
        labels = {
            "nombre": "Nombre",
            "apellidos": "Apellidos",
            "fecha_alta": "Fecha de Alta",
        }
        widgets = {
            "fecha_alta": forms.SelectDateWidget(years=range(2000, 2030))
        }

    def clean(self):
        super().clean()
        nombre = self.cleaned_data.get('nombre')
        if nombre and len(nombre) < 2:
            self.add_error('nombre', 'El nombre debe tener al menos 2 caracteres')
        return self.cleaned_data


class ProductoModelForm(ModelForm):
    categoria = forms.ChoiceField(
        label="Categoría",
        choices=Producto.CATEGORIAS,
        initial="ELE",
        widget=forms.Select()
    )
    
    class Meta:
        model = Producto
        fields = ['nombre', 'descripcion', 'categoria', 'precio', 'fecha_registro', 'usuario']
        labels = {
            "nombre": "Nombre del producto",
            "descripcion": "Descripción",
            "categoria": "Categoría",
            "precio": "Precio",
            "fecha_registro": "Fecha de Registro",
            "usuario": "Usuario propietario",
        }
        widgets = {
            "fecha_registro": forms.SelectDateWidget(years=range(2000, 2030)),
            "usuario": forms.Select(),
        }

    def clean(self):
        super().clean()
        nombre = self.cleaned_data.get('nombre')
        descripcion = self.cleaned_data.get('descripcion')
        precio = self.cleaned_data.get('precio')

        # 1. Validar nombre duplicado (controlando edición)
        producto_existente = Producto.objects.filter(nombre=nombre).first()
        if producto_existente is not None:
            if self.instance is None or producto_existente.id != self.instance.id:
                self.add_error('nombre', 'Ya existe un producto con ese nombre.')

        # 2. Validar mínimo 20 palabras en la descripción
        if descripcion:
            palabras = descripcion.split()
            if len(palabras) < 20:
                self.add_error(
                    'descripcion',
                    f'La descripción debe tener al menos 20 palabras (actualmente tiene {len(palabras)}).'
                )

        # 3. Validar que el precio esté en un rango determinado (ej. entre 1 y 5000)
        if precio is not None:
            if precio < 1 or precio > 5000:
                self.add_error('precio', 'El precio debe estar comprendido entre 1 € y 5000 €.')

        return self.cleaned_data


class BusquedaAvanzadaProductoForm(forms.Form):
    textoBusqueda = forms.CharField(label="Texto (Título o descripcion)", required=False)
    categorias = forms.MultipleChoiceField(
        label="Categorías",
        choices=Producto.CATEGORIAS,
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    autor = forms.ModelChoiceField(
        label="Filtrar por Usuario",
        queryset=Usuario.objects.all(),
        required=False,
        empty_label="Cualquier usuario"
    )
    precio_max = forms.DecimalField(label="Precio Máximo ($)", required=False)
    fecha_desde = forms.DateField(
        label="Fecha Desde",
        required=False,
        widget=forms.SelectDateWidget(years=range(2000, 2030))
    )
    fecha_hasta = forms.DateField(
        label="Fecha Hasta",
        required=False,
        widget=forms.SelectDateWidget(years=range(2000, 2030))
    )

    def clean(self):
        super().clean()
        textoBusqueda = self.cleaned_data.get('textoBusqueda')
        categorias = self.cleaned_data.get('categorias')
        usuario = self.cleaned_data.get('usuario')
        precio_max = self.cleaned_data.get('precio_max')
        fecha_desde = self.cleaned_data.get('fecha_desde')
        fecha_hasta = self.cleaned_data.get('fecha_hasta')

        if (textoBusqueda == "" and len(categorias) == 0 and usuario is None and precio_max is None and fecha_desde is None and fecha_hasta is None):
            self.add_error('textoBusqueda', 'Debe introducir al menos un valor en un campo del formulario')
        else:
            if textoBusqueda != "" and len(textoBusqueda) < 3:
                self.add_error('textoBusqueda', 'Debe introducir al menos 3 caracteres')

            if fecha_desde is not None and fecha_hasta is not None and fecha_hasta < fecha_desde:
                self.add_error('fecha_desde', 'La fecha hasta no puede ser menor que la fecha desde')
                self.add_error('fecha_hasta', 'La fecha hasta no puede ser menor que la fecha desde')

        return self.cleaned_data
