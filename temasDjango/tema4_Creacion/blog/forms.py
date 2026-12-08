import datetime
from django import forms
from .models import Usuario


class UsuarioForm(forms.Form):
    # Campo de texto para el nombre
    nombre = forms.CharField(label="Nombre",
                             required=True,
                             max_length=100,
                             help_text="100 caracteres como máximo")

    # EmailField es un CharField que además comprueba que tenga formato de correo
    correo_electronico = forms.EmailField(label="Email",
                                          required=True,
                                          max_length=150)

    # PasswordInput oculta lo que se escribe
    contrasena = forms.CharField(label="Contraseña",
                                 required=True,
                                 max_length=50,
                                 widget=forms.PasswordInput())

    # Campo de fecha; type="date" hace que el navegador muestre un calendario
    fecha_alta = forms.DateField(label="Fecha de alta",
                                 initial=datetime.date.today,
                                 widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"))

    # Validación en el servidor: el correo no puede estar repetido
    def clean(self):
        super().clean()
        correo = self.cleaned_data.get('correo_electronico')
        if correo and Usuario.objects.filter(correo_electronico=correo).exists():
            self.add_error('correo_electronico', 'Ya existe un usuario con ese correo')
        return self.cleaned_data