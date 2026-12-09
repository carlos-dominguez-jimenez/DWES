from django import forms
from django.forms import ModelForm
from .models import Usuario, Articulo


class UsuarioModelForm(ModelForm):
    class Meta:
        model = Usuario
        fields = ['nombre', 'apellidos', 'fecha_alta']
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


class ArticuloModelForm(ModelForm):
    class Meta:
        model = Articulo
        fields = ['titulo', 'contenido', 'categoria', 'fecha_publicacion', 'autor']
        labels = {
            "titulo": "Título del Artículo",
            "contenido": "Contenido",
            "categoria": "Categoría",
            "fecha_publicacion": "Fecha de Publicación",
            "autor": "Autor (Usuario)",
        }
        widgets = {
            "fecha_publicacion": forms.SelectDateWidget(years=range(2000, 2030)),
            "categoria": forms.Select(),
            "autor": forms.Select(),
        }

    def clean(self):
        super().clean()
        titulo = self.cleaned_data.get('titulo')
        contenido = self.cleaned_data.get('contenido')

        articulo_existente = Articulo.objects.filter(titulo=titulo).first()
        if articulo_existente is not None:
            if self.instance is None or articulo_existente.id != self.instance.id:
                self.add_error('titulo', 'Ya existe un artículo con ese título')

        if contenido and len(contenido) < 10:
            self.add_error('contenido', 'El contenido debe tener al menos 10 caracteres')

        return self.cleaned_data


class BusquedaAvanzadaArticuloForm(forms.Form):
    textoBusqueda = forms.CharField(label="Texto (Título o Contenido)", required=False)
    categorias = forms.MultipleChoiceField(
        label="Categorías",
        choices=Articulo.CATEGORIAS,
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    autor = forms.ModelChoiceField(
        label="Filtrar por Usuario",
        queryset=Usuario.objects.all(),
        required=False,
        empty_label="Cualquier usuario"
    )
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
        autor = self.cleaned_data.get('autor')
        fecha_desde = self.cleaned_data.get('fecha_desde')
        fecha_hasta = self.cleaned_data.get('fecha_hasta')

        if (textoBusqueda == "" and len(categorias) == 0 and autor is None and fecha_desde is None and fecha_hasta is None):
            self.add_error('textoBusqueda', 'Debe introducir al menos un valor en un campo del formulario')
            self.add_error('categorias', 'Debe introducir al menos un valor en un campo del formulario')
            self.add_error('autor', 'Debe introducir al menos un valor en un campo del formulario')
            self.add_error('fecha_desde', 'Debe introducir al menos un valor en un campo del formulario')
            self.add_error('fecha_hasta', 'Debe introducir al menos un valor en un campo del formulario')
        else:
            if textoBusqueda != "" and len(textoBusqueda) < 3:
                self.add_error('textoBusqueda', 'Debe introducir al menos 3 caracteres')

            if fecha_desde is not None and fecha_hasta is not None and fecha_hasta < fecha_desde:
                self.add_error('fecha_desde', 'La fecha hasta no puede ser menor que la fecha desde')
                self.add_error('fecha_hasta', 'La fecha hasta no puede ser menor que la fecha desde')

        return self.cleaned_data
