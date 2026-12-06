import datetime
from django import forms
from .models import Usuario

class UsuarioForm(forms.Form):
    #Definimos un campo de tipo Texto para el nombre
    nombre = forms.CharField(label="Nombre",
                             required=True,
                             max_length=100,
                             help_text="100 carácteres como máximo")

    #Definimos un campo de Tipo EmailField para el correo
    correo_electronico = forms.EmailField(label="email",
                                         required=True,
                                         max_length=150)

    contrasena = forms.CharField(label="contrasenia",
                                 required=True,
                                 max_length=50,
                                 widget=forms.PasswordInput())

    #Definimos un tipo Fecha para la fecha alta
    fecha_alta = forms.DateField(label="fecha_alta",
                                 initial=datetime.date.today,
                                 )